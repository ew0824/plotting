import pandas as pd
from pathlib import Path
from rosbags.typesys import Stores, get_typestore, get_types_from_msg
from rosbags.highlevel import AnyReader

def register_custom_messages():
    """
    (1) Create a ROS2 Foxy typestore
    (2) Walk through all .msg files under `path`
    (3) Register them so rosbags can deserialize your cosmo_msgs types
    """
    # start with the built-in Foxy typestore
    typestore = get_typestore(Stores.ROS2_FOXY)
    # 1) gc_interfaces
    gc_path = '/home/grasswonder/Admond/robocup/robocup/ros2/install/gc_interfaces/share/gc_interfaces/msg'
    for p in Path(gc_path).glob('*.msg'):
        add = get_types_from_msg(p.read_text(), f'gc_interfaces/msg/{p.stem}')
        typestore.register(add)

    # 2) vision_interfaces
    vis_path = '/home/grasswonder/Admond/robocup/robocup/ros2/install/vision_interfaces/share/vision_interfaces/msg'
    for p in Path(vis_path).glob('*.msg'):
        add = get_types_from_msg(p.read_text(), f'vision_interfaces/msg/{p.stem}')
        typestore.register(add)

    # (repeat if you have any other custom‐msg packages)
    return typestore


def extract_topics_from_rosbag(typestore, bag_path, topics):
    """
    Modified so that if topic == '/artemis2/obstacle_matrix', we grab:
      - t: timestamp (in seconds)
      - data: flattened float32 array
      - dims: a Python list of dimension sizes, so you can reshape later
    """
    rows = {t: [] for t in topics}

    with AnyReader([bag_path], default_typestore=typestore) as reader:
        conns = [c for c in reader.connections if c.topic in topics]
        for c, t, raw in reader.messages(conns):
            msg = reader.deserialize(raw, c.msgtype)
            stamp = t * 1e-9  # convert ROS nanoseconds → seconds

            if c.topic == '/artemis2/obstacle_matrix':
                # msg: vision_interfaces/msg/Float32MultiArrayStamped
                #   - msg.array is a Float32MultiArray
                #   - msg.array.layout.dim is a list of dims; each has .size
                flat_list = list(msg.array.data)  # a Python list of floats
                dims = [d.size for d in msg.array.layout.dim]
                rows[c.topic].append({
                    't': stamp,
                    'data': flat_list,
                    'dims': dims,
                })
    return rows

