#!/usr/bin/env python3
"""Render README.md (GitLab group page) and profile/README.md (GitHub org page) from repos.yml.

With GITLAB_TOKEN set, each repo's latest release, template version and build status are
fetched from GitLab; values in repos.yml are the fallback when a fetch fails.
"""

import argparse
import os
import re
import sys
from pathlib import Path

import gitlab
import jinja2
import yaml
from packaging.version import InvalidVersion, Version

ROOT = Path(__file__).resolve().parent
OUTPUTS = {"gitlab": Path("README.md"), "github": Path("profile/README.md")}
GITLAB_URL = os.environ.get("CI_SERVER_URL", "https://gitlab.uzh.ch")

SECTION_DEFAULTS = {"label": None, "template": True}
REPO_DEFAULTS = {
    "group": "BAL-ORX",
    "branch": "main",
    "label": "",
    "public": False,
    "badges": True,
    "release": None,
    "template": None,
    "amd64": False,
    "arm64": False,
}


def version_key(tag):
    """Sort key for tags such as `1.2.0` or `template/0.8.0`."""
    try:
        return Version(tag.rsplit("/", 1)[-1])
    except InvalidVersion:
        return Version("0")


def fetch(gl, repo):
    """Live values for one repo; anything that can't be fetched is left out."""
    try:
        project = gl.projects.get(repo["path"])
    except gitlab.GitlabError as e:
        print(f"warning: {repo['path']}: {e.error_message}, using repos.yml", file=sys.stderr)
        return {}

    found = {}
    releases = project.releases.list(get_all=True)
    if releases:
        found["release"] = max((r.tag_name for r in releases), key=version_key).rsplit("/", 1)[-1]

    try:
        raw = project.files.raw("scripts/TEMPLATE_VERSION", ref=repo["branch"])
        found["template"] = raw.decode().strip()
    except gitlab.GitlabError:
        pass

    pipelines = project.pipelines.list(ref=repo["branch"], scope="finished", per_page=1, get_all=False)
    if pipelines:
        found["amd64"] = pipelines[0].status == "success"

    try:
        svg = project.artifacts.raw(repo["branch"], "arm64.svg", "badge:arm64").decode()
        found["arm64"] = "passed" in re.findall(r"<text[^>]*>([^<]*)", svg)
    except gitlab.GitlabError:
        pass

    return found


def normalize(section, gl, parent=None):
    s = {**SECTION_DEFAULTS, **(parent or {}), **section}
    if "subsections" in s:
        inherited = {k: s[k] for k in SECTION_DEFAULTS}
        s["subsections"] = [normalize(sub, gl, inherited) for sub in s["subsections"]]
        return s
    repos = []
    for r in s["repos"]:
        r = {**REPO_DEFAULTS, **r}
        r["path"] = f"{r['group']}/{r['name']}"
        if gl:
            r.update(fetch(gl, r))
        repos.append(r)
    s["repos"] = repos
    return s


def render(gl):
    data = yaml.safe_load((ROOT / "repos.yml").read_text())
    sections = [normalize(s, gl) for s in data["sections"]]
    env = jinja2.Environment(
        loader=jinja2.FileSystemLoader(ROOT),
        undefined=jinja2.StrictUndefined,
        keep_trailing_newline=True,
    )
    template = env.get_template("README.md.j2")
    return {OUTPUTS[t]: template.render(target=t, sections=sections) for t in OUTPUTS}


def commit(gl, changed):
    project = gl.projects.get(os.environ["CI_PROJECT_ID"])
    project.commits.create({
        "branch": os.environ["CI_COMMIT_BRANCH"],
        "commit_message": "docs: update generated READMEs [skip ci]",
        "actions": [{"action": "update", "file_path": str(p), "content": t} for p, t in changed.items()],
    })


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--commit", action="store_true", help="commit changed files to the current branch (CI only)")
    args = parser.parse_args()

    token = os.environ.get("GITLAB_TOKEN")
    if args.commit and not token:
        sys.exit("--commit needs GITLAB_TOKEN")
    gl = gitlab.Gitlab(GITLAB_URL, private_token=token) if token else None

    changed = {}
    for path, text in render(gl).items():
        file = ROOT / path
        if file.exists() and file.read_text() == text:
            continue
        file.parent.mkdir(exist_ok=True)
        file.write_text(text)
        changed[path] = text
        print(f"wrote {path}")

    if args.commit and changed:
        commit(gl, changed)
        print("committed")


if __name__ == "__main__":
    main()
