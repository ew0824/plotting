
from rosbags.highlevel import AnyReader

def extract_topics_from_rosbag(typestore, bag, topics, JOINTS):
    rows = {t: [] for t in topics}

    with AnyReader([bag], default_typestore=typestore) as reader:
        conns = [c for c in reader.connections if c.topic in topics]
        for c, t, raw in reader.messages(conns):
            msg = reader.deserialize(raw, c.msgtype) # Python-obj, no ROS needed
            stamp = t * 1e-9

            if c.topic == '/cosmo/joint_state':
                for j, name in enumerate(JOINTS):
                    rows[c.topic].extend([
                        {'t': stamp, 'joint': name, 'signal': 'pos', 'val': msg.q[j]},
                        {'t': stamp, 'joint': name, 'signal': 'vel', 'val': msg.dq[j]},
                        {'t': stamp, 'joint': name, 'signal': 'tau', 'val': msg.u[j]},
                        {'t': stamp, 'joint': name, 'signal': 'error', 'val': msg.errors[j]},
                    ])
            elif c.topic == '/cosmo/rl_commands': # RL command topic (no errors field)
                for j, name in enumerate(JOINTS):
                    rows[c.topic].append({'t': stamp, 'joint': name, 'signal': 'cmd', 'val': msg.q[j]})
            
            elif c.topic == '/cosmo/estimator_state':
                for i in range(3):
                    rows[c.topic].append({
                        't': stamp,
                        'field': f'v_bb_{i}',
                        'val': msg.v_bb[i],
                    })

            elif c.topic == '/cosmo/projected_gravity':
                for i in range(3):
                    rows[c.topic].append({
                        't': stamp,
                        'field': f'a_bb_{i}',
                        'val': msg.a_bb[i],
                    })
    # state_df['t'] = state_df['t'] * 1e-9
    # cmd_df['t'] = cmd_df['t'] * 1e-9

    return rows