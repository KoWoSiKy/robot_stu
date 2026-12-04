import launch
import launch_ros
from ament_index_python.packages import get_package_share_directory
import os

def generate_launch_description():
    # 获取默认的 URDF 文件路径
    urdf_package_path = get_package_share_directory('fishbot_description')
    default_urdf_file_path = os.path.join(urdf_package_path, 'urdf', 'fishbot', 'fishbot.urdf.xacro')
    # 声明一个urdf目录的参数，方便修改
    action_declare_arg_mode_path = launch.actions.DeclareLaunchArgument(name='model',default_value=str(default_urdf_file_path),description='加载的模型文件路径')
    # 获取rviz配置文件路径
    rviz_config_file_path = os.path.join(urdf_package_path, 'config', 'display_robot.rviz')
    # 声明一个rviz配置文件路径参数，
    # 通过文件路径，获取内容，并转换成参数值对象，以供传入 robot_state_publisher 节点
    robot_description = launch_ros.parameter_descriptions.ParameterValue(
    launch.substitutions.Command(['xacro ',launch.substitutions.LaunchConfiguration('model')]),value_type=str)
    # 状态发布节点
    robot_state_publisher_node = launch_ros.actions.Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        parameters=[{'robot_description': robot_description}],)
    # 关闭状态发布节点
    joint_state_publisher_node = launch_ros.actions.Node(
        package='joint_state_publisher',
        executable='joint_state_publisher',
        )
    # rviz节点
    rviz_node = launch_ros.actions.Node(
        package='rviz2',
        executable='rviz2',
        arguments=['-d', rviz_config_file_path]
    )
    return launch.LaunchDescription([
        action_declare_arg_mode_path,
        joint_state_publisher_node,
        robot_state_publisher_node,
        rviz_node
    ])