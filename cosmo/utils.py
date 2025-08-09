
from rosbags.typesys import Stores, get_typestore, get_types_from_msg # FOXY msg defs
from pathlib import Path

def register_custom_messages(path='/home/grasswonder/cosmo-dev/ros2/install/cosmo_msgs/share/cosmo_msgs/msg'):
    # A prototype that already knows FOXY
    typestore = get_typestore(Stores.ROS2_FOXY)

    msg_dir = Path(path)
    add_types = {}
    for p in msg_dir.glob('*.msg'):
        add_types.update(get_types_from_msg(p.read_text(), f'cosmo_msgs/msg/{p.stem}'))
        # print(f"Registering {p}")÷

    typestore.register(add_types)

    return typestore


def reset_initial_time(dfs):
    t0 = min(df['t'].min() for df in dfs)

    for df in dfs:
        df['t'] = df['t'] - t0

    return dfs

def get_interval(dfs, t0, length=60.0):
    # show original
    print("Interval before →",
          dfs[0]['t'].min(), "to", dfs[0]['t'].max())

    clipped = []
    for df in dfs:
        # 1) build mask with & and parentheses
        mask = (df['t'] >= t0) & (df['t'] <= t0 + length)
        # 2) slice, copy, reset index
        df_clip = df.loc[mask].copy().reset_index(drop=True)
        # 3) zero-base
        df_clip['t'] -= t0
        clipped.append(df_clip)

    # show result on the first DF
    print("Interval after  →",
          clipped[0]['t'].min(), "to", clipped[0]['t'].max())

    return clipped
    

