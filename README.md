# gitlab.uzh.ch/BAL-ORX

<!-- internal landing page -->

## Template Repository

| Repository | Release | amd64 | arm64 |
| ---------- | -------- | ----- | ----- |
| [isaac_ros_ws_template](https://gitlab.uzh.ch/BAL-ORX/isaac_ros_ws_template) | 0.8.0 | ✅ | ✅ |

## Device Drivers

### OR-X

| Device | Repository | Release | Template | amd64 | arm64 |
| ------ | ---------- | ------- | -------- | ----- | ----- |
| Atracsys [FusionTrack 500](https://atracsys.com/product/fusiontrack-500/) | [atracsys_ros](https://gitlab.uzh.ch/BAL-ORX/atracsys_ros) | [![release](https://gitlab.uzh.ch/BAL-ORX/atracsys_ros/-/badges/release.svg)](https://gitlab.uzh.ch/BAL-ORX/atracsys_ros/-/releases) | [![template-version](https://gitlab.uzh.ch/BAL-ORX/atracsys_ros/-/jobs/artifacts/main/raw/template-version.svg?job=doctor)](https://gitlab.uzh.ch/BAL-ORX/atracsys_ros/-/blob/main/scripts/TEMPLATE_VERSION) | [![amd64](https://gitlab.uzh.ch/BAL-ORX/atracsys_ros/badges/main/pipeline.svg?ignore_skipped=true&key_text=amd64)](https://gitlab.uzh.ch/BAL-ORX/atracsys_ros/-/pipelines?ref=main) | [![arm64](https://gitlab.uzh.ch/BAL-ORX/atracsys_ros/-/jobs/artifacts/main/raw/arm64.svg?job=badge:arm64)](https://gitlab.uzh.ch/BAL-ORX/atracsys_ros/-/pipelines?ref=main) |
| GE Healthcare [Logiq E10](https://landing1.gehealthcare.com/logiq-focus.html) | [ge_ultrasound](https://gitlab.uzh.ch/BAL-ORX/ge_ultrasound) | 1.0.0 | 0.7.0 | ✅ | ❌ |
| Luxonis [OAK 4 D](https://shop.luxonis.com/products/oak-4-d-ea) & [OAK 4 FFC](https://shop.luxonis.com/products/oak-4-ffc) | [isaac_ros_depthai](https://gitlab.uzh.ch/BAL-ORX/isaac_ros_depthai) | _None_ | 0.7.0 | ✅ | ✅ |
| Realsense [D405](https://www.realsenseai.com/products/d405-series/) & [D435i](https://www.realsenseai.com/product-family/430-series/) | [isaac_ros_realsense](https://gitlab.uzh.ch/BAL-ORX/isaac_ros_realsense) | 1.0.0 | 0.7.0 | ✅ | ✅ |
| Resense [Hex32](https://www.resense.io/en-en/force-torque-sensors) | [isaac_ros_resense](https://gitlab.uzh.ch/BAL-ORX/isaac_ros_resense) | 1.0.0 | 0.7.0 | ✅ | ✅ |
| Xsens [MTi-610](https://www.xsens.com/sensor-modules/xsens-mti-610-imu) | [isaac_ros_xsens_sync](https://gitlab.uzh.ch/BAL-ORX/isaac_ros_xsens_sync) | _None_ | 0.7.0 | ✅ | ❌ |
| StereoLabs [ZED 2](https://www.stereolabs.com/en-ch/products/zed-2) & [ZED Mini](https://www.stereolabs.com/en-eu/store/products/zed-mini) | [isaac_ros_zed](https://gitlab.uzh.ch/BAL-ORX/isaac_ros_zed) | 1.0.0 | 0.7.0 | ✅ | ✅ |

### ROCS

<!-- NOTE: there is in a different org and maintained by someone else -->
| Device | Repository | Release | Template | amd64 | arm64 |
| ------ | ---------- | ------- | -------- | ----- | ----- |
| Vicon [Vero 1.3](https://www.vicon.com/hardware/cameras/vero-family/) | [isaac_ros_vicon](https://gitlab.uzh.ch/BAL-ROCS/isaac_ros_vicon) | _None_ | 0.7.0 | ✅ | ❌ |

## Support Packages

| Functionality | Repository | Release | Template | amd64 | arm64 |
| ------------- | ---------- | ------- | -------- | ----- | ----- |
| - Marker calibration for IR-tracker </br> - Hand-eye calibration for ultrasound probes  | [atracsys_marker_calibration](https://gitlab.uzh.ch/BAL-ORX/atracsys_marker_calibration) | 1.0.0 | 0.7.0 | ✅ | ✅ |
|  | [isaac_ros_atracsys_synchronization](https://gitlab.uzh.ch/BAL-ORX/isaac_ros_atracsys_synchronization) | _None_ | 0.7.0 | ✅ | ✅ |
| generic workspace for visualization and debug | [isaac_ros_workspace](https://gitlab.uzh.ch/BAL-ORX/isaac_ros_workspace) | 1.0.0 | 0.7.0 | ✅ | ✅ |


<!-- 
Furthermore, there are the plugins (not workspaces, usually included as submodules or as apt packages from our internal package registry):
atracsys_msgs
data_annotation_msgs
rqt_atracsys
rqt_bag_recorder
rqt_data_annotator
rqt_marker_viewer
rviz_marker_viewer
synchronization_msgs

There are also the following repos, which I need to verify and review before I would be willing to add them to the list:
isaac_ros_franka
isaac_ros_lbr_stack
v4l2_input_ros -->