import matplotlib
matplotlib.use('Agg')  # 非交互式后端
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import networkx as nx

def draw_star_topo():
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.set_xlim(-3, 3)
    ax.set_ylim(-2, 2)
    ax.set_aspect('equal')
    ax.axis('off')
    ax.set_title('Star Topology (星型拓扑)', fontsize=14, fontweight='bold')
    
    # 中心节点
    circle = plt.Circle((0, 0), 0.3, color='lightblue', ec='blue', linewidth=2)
    ax.add_patch(circle)
    ax.text(0, 0, 's1', ha='center', va='center', fontsize=10, fontweight='bold')
    
    # 外围节点
    positions = {
        'arith\n10.0.0.2': (-2, 1), 'web\n10.0.0.3': (-1, 1.5),
        'ari\n10.0.0.4': (1, 1.5), 'host\n10.0.0.5': (2, 1),
        'client\n10.0.0.6': (0, -1.5)
    }
    
    for name, (x, y) in positions.items():
        circle = plt.Circle((x, y), 0.35, color='lightgreen', ec='green', linewidth=1.5)
        ax.add_patch(circle)
        ax.text(x, y, name, ha='center', va='center', fontsize=8)
        ax.plot([x, 0], [y, 0], 'k-', linewidth=1)
    
    # NAT
    ax.text(-2.5, 0, 'NAT', ha='center', va='center', fontsize=10,
            bbox=dict(boxstyle='ellipse', facecolor='yellow', ec='orange'))
    ax.plot([-2.5, -0.35], [0, 0], 'k-', linewidth=1)
    
    plt.tight_layout()
    plt.savefig('topo_star.png', dpi=150, bbox_inches='tight')
    plt.close()
    print("星型拓扑已生成: topo_star.png")

def draw_cascaded_topo():
    fig, ax = plt.subplots(figsize=(12, 6))
    ax.set_xlim(-3, 5)
    ax.set_ylim(-2, 2)
    ax.set_aspect('equal')
    ax.axis('off')
    ax.set_title('Cascaded Topology (级联拓扑)', fontsize=14, fontweight='bold')
    
    def draw_switch(x, label):
        rect = plt.Rectangle((x-0.3, -0.25), 0.6, 0.5, 
                              color='lightblue', ec='blue', linewidth=2)
        ax.add_patch(rect)
        ax.text(x, 0, label, ha='center', va='center', fontsize=10, fontweight='bold')
    
    def draw_host(x, y, name, ip):
        circle = plt.Circle((x, y), 0.3, color='lightgreen', ec='green', linewidth=1.5)
        ax.add_patch(circle)
        ax.text(x, y, f'{name}\n{ip}', ha='center', va='center', fontsize=7)
    
    # Switches
    draw_switch(-1.5, 's1')
    draw_switch(2, 's2')
    
    # Hosts
    draw_host(-2.5, 1, 'client', '10.0.0.6')
    draw_host(-2.5, -1, 'host', '10.0.0.5')
    draw_host(3.5, 1, 'ari', '10.0.0.4')
    draw_host(3.5, 0, 'arith', '10.0.0.2')
    draw_host(3.5, -1, 'web', '10.0.0.3')
    
    # Links
    ax.plot([-2.5, -1.8], [1, 0], 'k-', linewidth=1)
    ax.plot([-2.5, -1.8], [-1, 0], 'k-', linewidth=1)
    ax.plot([-0.9, 1.7], [0, 0], 'k-', linewidth=1)
    ax.plot([2.3, 3.2], [0, 1], 'k-', linewidth=1)
    ax.plot([2.3, 3.2], [0, 0], 'k-', linewidth=1)
    ax.plot([2.3, 3.2], [0, -1], 'k-', linewidth=1)
    
    # NAT
    ax.text(-2.5, 0, 'NAT', ha='center', va='center', fontsize=10,
            bbox=dict(boxstyle='ellipse', facecolor='yellow', ec='orange'))
    ax.plot([-2.5, -1.8], [0, 0], 'k-', linewidth=1)
    
    plt.tight_layout()
    plt.savefig('topo_cascaded.png', dpi=150, bbox_inches='tight')
    plt.close()
    print("级联拓扑已生成: topo_cascaded.png")

def draw_complex_hybrid_topo():
    fig, ax = plt.subplots(figsize=(14, 8))
    ax.set_xlim(-4, 8)
    ax.set_ylim(-3, 3)
    ax.set_aspect('equal')
    ax.axis('off')
    ax.set_title('Complex Hybrid Topology (复杂混合拓扑)', fontsize=14, fontweight='bold')

    def draw_switch(x, y, name, label, color='lightblue'):
        rect = plt.Rectangle((x-0.35, y-0.25), 0.7, 0.5,
                              color=color, ec='blue', linewidth=2)
        ax.add_patch(rect)
        ax.text(x, y, label, ha='center', va='center', fontsize=9, fontweight='bold')

    def draw_host(x, y, name, ip, color='lightgreen'):
        circle = plt.Circle((x, y), 0.35, color=color, ec='green', linewidth=1.5)
        ax.add_patch(circle)
        ax.text(x, y, f'{name}\n{ip}', ha='center', va='center', fontsize=7)

    def draw_label(x, y, text, color='gray'):
        ax.text(x, y, text, ha='center', va='center', fontsize=9,
                color=color, style='italic')

    # Core layer
    draw_label(0, 2.2, '核心层 (Core)', 'blue')
    ax.text(-3.5, 1.5, 'NAT', ha='center', va='center', fontsize=10,
            bbox=dict(boxstyle='ellipse', facecolor='yellow', ec='orange'))
    draw_switch(-1.5, 1.5, 's1', 's1')
    draw_switch(1.5, 1.5, 's2', 's2')
    ax.plot([-3.5, -1.85], [1.5, 1.5], 'k-', linewidth=1)
    ax.plot([-0.85, 1.15], [1.5, 1.5], 'k-', linewidth=1)

    # Access layer
    draw_label(-3, 0, '接入层 (Access)', 'green')
    draw_switch(-3, -0.5, 's3', 's3\n(办公区)', '#c0e0ff')
    draw_switch(3, -0.5, 's4', 's4\n(数据中心)', '#c0e0ff')
    ax.plot([-2.15, -3], [1.5, -0.5], 'k-', linewidth=1)
    ax.plot([1.85, 3], [1.5, -0.5], 'k-', linewidth=1)

    # Containers layer
    draw_label(-3, -2.5, '终端节点', 'gray')

    draw_host(-3.5, -2, 'client', '10.0.0.6')
    draw_host(-2.5, -2, 'host', '10.0.0.5')
    ax.plot([-3.5, -3], [-2, -0.75], 'k-', linewidth=1)
    ax.plot([-2.5, -3], [-2, -0.75], 'k-', linewidth=1)

    draw_host(2, -2, 'ari', '10.0.0.4')
    draw_host(3, -2, 'arith', '10.0.0.2')
    draw_host(4, -2, 'web', '10.0.0.3')
    ax.plot([2, 3], [-2, -0.75], 'k-', linewidth=1)
    ax.plot([3, 3], [-2, -0.75], 'k-', linewidth=1)
    ax.plot([4, 3], [-2, -0.75], 'k-', linewidth=1)

    plt.tight_layout()
    plt.savefig('topo_complex_hybrid.png', dpi=150, bbox_inches='tight')
    plt.close()
    print("复杂混合拓扑已生成: topo_complex_hybrid.png")


def draw_failover_topo():
    """绘制故障切换拓扑 - 主干路径拥塞时切换到备份路径"""
    fig, ax = plt.subplots(figsize=(16, 10))
    ax.set_xlim(-5, 10)
    ax.set_ylim(-4, 3)
    ax.set_aspect('equal')
    ax.axis('off')
    ax.set_title('Failover Topology (故障切换拓扑) - STP自动切换', fontsize=14, fontweight='bold')

    def draw_switch(x, y, name, color='lightblue'):
        rect = plt.Rectangle((x-0.35, y-0.25), 0.7, 0.5, color=color, ec='blue', linewidth=2)
        ax.add_patch(rect)
        ax.text(x, y, name, ha='center', va='center', fontsize=9, fontweight='bold')

    def draw_host(x, y, name, ip, color='lightgreen'):
        circle = plt.Circle((x, y), 0.35, color=color, ec='green', linewidth=1.5)
        ax.add_patch(circle)
        ax.text(x, y, f'{name}\n{ip}', ha='center', va='center', fontsize=7)

    def draw_label(x, y, text, color='gray'):
        ax.text(x, y, text, ha='center', va='center', fontsize=9, color=color, style='italic')

    # 核心层
    draw_label(0, 2.5, '核心层 (Core)', 'blue')
    draw_switch(-1.5, 1.5, 's1', 'lightblue')
    draw_switch(1.5, 1.5, 's2', 'lightblue')
    ax.text(-3.5, 1.5, 'NAT', ha='center', va='center', fontsize=10,
            bbox=dict(boxstyle='ellipse', facecolor='yellow', ec='orange'))
    ax.plot([-3.5, -1.85], [1.5, 1.5], 'k-', linewidth=1)

    # 主干路径 (拥塞路径) - 红色虚线
    ax.plot([-0.85, 1.15], [1.5, 1.5], 'r--', linewidth=2, label='主干路径 (拥塞)')
    ax.text(0.15, 1.7, 's1-s2 (拥塞)', ha='center', va='center', fontsize=8, color='red')

    # 备份路径 - 绿色实线
    draw_switch(-0.5, 0, 's5', '#90EE90')
    draw_switch(0.5, 0, 's6', '#90EE90')
    ax.plot([-0.85, -0.5], [1.5, 0], 'g-', linewidth=2)
    ax.plot([-0.15, 0.15], [0, 0], 'g-', linewidth=2)
    ax.plot([0.85, 1.15], [1.5, 0], 'g-', linewidth=2)
    ax.text(0, -0.4, '备份路径 (s5-s6)', ha='center', va='center', fontsize=8, color='green')

    # 接入层
    draw_label(-4, -0.5, '办公区', 'green')
    draw_switch(-3.5, -1.5, 's3', '#c0e0ff')
    draw_label(5, -0.5, '数据中心', 'green')
    draw_switch(5, -1.5, 's4', '#c0e0ff')

    # 链路
    ax.plot([-2.15, -3.5], [1.5, -1.5], 'k-', linewidth=1)  # s1-s3
    ax.plot([1.85, 5], [1.5, -1.5], 'k-', linewidth=1)     # s2-s4

    # 客户端节点
    draw_host(-4, -3, 'client', '10.0.0.6')
    draw_host(-3, -3, 'host', '10.0.0.5')
    ax.plot([-4, -3.5], [-3, -1.75], 'k-', linewidth=1)
    ax.plot([-3, -3.5], [-3, -1.75], 'k-', linewidth=1)

    # 服务器节点
    draw_host(4, -3, 'ari', '10.0.0.4')
    draw_host(5, -3, 'arith', '10.0.0.2')
    draw_host(6, -3, 'web', '10.0.0.3')
    ax.plot([4, 5], [-3, -1.75], 'k-', linewidth=1)
    ax.plot([5, 5], [-3, -1.75], 'k-', linewidth=1)
    ax.plot([6, 5], [-3, -1.75], 'k-', linewidth=1)

    # 图例
    ax.plot([], [], 'r--', linewidth=2, label='主干路径 (可能拥塞)')
    ax.plot([], [], 'g-', linewidth=2, label='备份路径 (s5-s6, 更多跳数)')
    ax.legend(loc='upper right', fontsize=9)

    plt.tight_layout()
    plt.savefig('topo_failover.png', dpi=150, bbox_inches='tight')
    plt.close()
    print("故障切换拓扑已生成: topo_failover.png")


def draw_ecmp_failover_topo():
    """绘制ECMP多路径+故障自动切换拓扑"""
    fig, ax = plt.subplots(figsize=(18, 10))
    ax.set_xlim(-5, 12)
    ax.set_ylim(-4.5, 3.5)
    ax.set_aspect('equal')
    ax.axis('off')
    ax.set_title('ECMP Failover Topology (ECMP多路径故障切换拓扑)\n'
                 '主路径拥塞时自动切换到备用路径', fontsize=14, fontweight='bold')

    def draw_switch(x, y, name, color='lightblue'):
        rect = plt.Rectangle((x-0.35, y-0.25), 0.7, 0.5, color=color, ec='blue', linewidth=2)
        ax.add_patch(rect)
        ax.text(x, y, name, ha='center', va='center', fontsize=9, fontweight='bold')

    def draw_host(x, y, name, ip, color='lightgreen'):
        circle = plt.Circle((x, y), 0.35, color=color, ec='green', linewidth=1.5)
        ax.add_patch(circle)
        ax.text(x, y, f'{name}\n{ip}', ha='center', va='center', fontsize=7)

    def draw_label(x, y, text, color='gray'):
        ax.text(x, y, text, ha='center', va='center', fontsize=9, color=color, style='italic')

    # NAT
    ax.text(-3.5, 2, 'NAT', ha='center', va='center', fontsize=10,
            bbox=dict(boxstyle='ellipse', facecolor='yellow', ec='orange'))

    # 核心层
    draw_label(0, 2.8, '核心层 (Core)', 'blue')
    draw_switch(0, 2, 's1', 'lightblue')

    # 主干路径交换机
    draw_switch(2, 2, 's2', 'lightblue')
    ax.plot([-0.35, 1.65], [2, 2], 'k-', linewidth=1)

    # NAT连接
    ax.plot([-3.5, -0.35], [2, 2], 'k-', linewidth=1)

    # 主路径 (s1-s2) - 红色虚线，表示拥塞
    ax.annotate('', xy=(1.65, 2), xytext=(0.35, 2),
                arrowprops=dict(arrowstyle='->', color='red', lw=2, ls='--'))
    ax.text(1, 2.25, 's1-s2\n(主路径, 拥塞)\nbw=10Mbps\ndelay=50ms', ha='center',
            va='center', fontsize=7, color='red')

    # 备份路径交换机
    draw_switch(4.5, 2, 's5', '#90EE90')
    draw_switch(6.5, 2, 's6', '#90EE90')

    # 备份路径链路 - 绿色实线
    ax.plot([2.35, 4.15], [2, 2], 'g-', linewidth=2)
    ax.plot([4.85, 6.15], [2, 2], 'g-', linewidth=2)
    ax.text(3.5, 2.25, 's5\n(备份)', ha='center', va='center', fontsize=7, color='green')
    ax.text(5.5, 2.25, 's6\n(备份)', ha='center', va='center', fontsize=7, color='green')

    # s6 到 s4 的链路
    draw_switch(8.5, 2, 's4', '#c0e0ff')
    ax.plot([7.15, 8.15], [2, 2], 'g-', linewidth=2)
    ax.text(7.5, 2.25, 's4\n(数据中心)', ha='center', va='center', fontsize=7, color='green')

    # 接入层
    draw_label(-3.5, 0.5, '接入层\n(Access)', 'green')
    draw_switch(-3.5, 0, 's3\n(办公区)', '#c0e0ff')
    ax.plot([-3.5, -0.35], [0, 2], 'k-', linewidth=1)
    ax.plot([-3.5, 4.15], [0, 2], 'b:', linewidth=1, alpha=0.5)  # 备用接入

    # 客户端节点
    draw_host(-4.5, -2, 'client', '10.0.0.6')
    draw_host(-2.5, -2, 'host', '10.0.0.5')
    ax.plot([-4.5, -3.5], [-2, 0], 'k-', linewidth=1)
    ax.plot([-2.5, -3.5], [-2, 0], 'k-', linewidth=1)

    # 服务器节点
    draw_host(7, -2, 'ari', '10.0.0.4')
    draw_host(8.5, -2, 'arith', '10.0.0.2')
    draw_host(10, -2, 'web', '10.0.0.3')
    ax.plot([7, 8.5], [-2, 2], 'k-', linewidth=1)
    ax.plot([8.5, 8.5], [-2, 2], 'k-', linewidth=1)
    ax.plot([10, 8.5], [-2, 2], 'k-', linewidth=1)

    # 图例
    ax.plot([], [], 'r--', linewidth=2, label='主路径 (带宽受限/拥塞)')
    ax.plot([], [], 'g-', linewidth=2, label='备用路径 (高带宽/低延迟)')
    ax.plot([], [], 'b:', linewidth=1, alpha=0.5, label='备用接入路径')
    ax.legend(loc='lower right', fontsize=9)

    # 流量路径说明框
    props = dict(boxstyle='round', facecolor='wheat', alpha=0.8)
    ax.text(-4, -3.8,
            'ECMP多路径路由:\n'
            '  正常: 流量同时走主路径和备用路径(负载均衡)\n'
            '  拥塞: 主路径带宽>80%时，自动切换到备用路径\n'
            '  恢复: 主路径恢复正常后，流量切回主路径',
            fontsize=8, verticalalignment='top', bbox=props)

    plt.tight_layout()
    plt.savefig('topo_ecmp_failover.png', dpi=150, bbox_inches='tight')
    plt.close()
    print("ECMP多路径故障切换拓扑已生成: topo_ecmp_failover.png")

def draw_policy_routing_topo():
    """绘制策略路由故障切换拓扑"""
    fig, ax = plt.subplots(figsize=(16, 10))
    ax.set_xlim(-5, 10)
    ax.set_ylim(-4, 3)
    ax.set_aspect('equal')
    ax.axis('off')
    ax.set_title('Policy Routing Failover Topology (策略路由故障切换拓扑)\n'
                 '主路径故障时自动切换到备份路径', fontsize=14, fontweight='bold')

    def draw_switch(x, y, name, color='lightblue'):
        rect = plt.Rectangle((x-0.35, y-0.25), 0.7, 0.5, color=color, ec='blue', linewidth=2)
        ax.add_patch(rect)
        ax.text(x, y, name, ha='center', va='center', fontsize=9, fontweight='bold')

    def draw_host(x, y, name, ip, color='lightgreen'):
        circle = plt.Circle((x, y), 0.35, color=color, ec='green', linewidth=1.5)
        ax.add_patch(circle)
        ax.text(x, y, f'{name}\n{ip}', ha='center', va='center', fontsize=7)

    def draw_label(x, y, text, color='gray'):
        ax.text(x, y, text, ha='center', va='center', fontsize=9, color=color, style='italic')

    # NAT
    ax.text(-3.5, 2, 'NAT', ha='center', va='center', fontsize=10,
            bbox=dict(boxstyle='ellipse', facecolor='yellow', ec='orange'))

    # 核心层
    draw_label(0, 2.8, '核心层 (Core)', 'blue')
    draw_switch(-1.5, 1.5, 's1', 'lightblue')
    draw_switch(1.5, 1.5, 's2', 'lightblue')
    ax.plot([-3.5, -1.85], [1.5, 1.5], 'k-', linewidth=1)

    # 主路径 (s1-s2) - 红色虚线，表示故障/丢包
    ax.annotate('', xy=(1.15, 1.5), xytext=(-0.85, 1.5),
                arrowprops=dict(arrowstyle='->', color='red', lw=2, ls='--'))
    ax.text(0.15, 1.75, 's1-s2 (故障)', ha='center', va='center', fontsize=8, color='red')
    ax.text(0.15, 1.55, 'loss=95%', ha='center', va='center', fontsize=7, color='red')
    ax.text(0.15, 1.35, 'bw=10Mbps', ha='center', va='center', fontsize=7, color='red')
    ax.text(0.15, 1.15, 'delay=100ms', ha='center', va='center', fontsize=7, color='red')

    # 备份路径交换机
    draw_switch(-0.5, 0, 's5', '#90EE90')
    draw_switch(0.5, 0, 's6', '#90EE90')

    # 备份路径链路 - 绿色实线
    ax.plot([-0.85, -0.5], [1.5, 0], 'g-', linewidth=2)
    ax.plot([-0.15, 0.15], [0, 0], 'g-', linewidth=2)
    ax.plot([0.85, 1.15], [1.5, 0], 'g-', linewidth=2)
    ax.text(0, -0.4, '备份路径 (s5-s6)', ha='center', va='center', fontsize=8, color='green')
    ax.text(-0.5, 0.45, 'bw=100Mbps', ha='center', va='center', fontsize=6, color='green')
    ax.text(0.5, 0.45, 'bw=100Mbps', ha='center', va='center', fontsize=6, color='green')

    # 接入层
    draw_switch(0, -1.5, 's4', '#c0e0ff')
    draw_switch(-1.5, -3, 's3', '#c0e0ff')
    ax.plot([-0.35, 0], [0, -1.25], 'g-', linewidth=2)  # s6-s4
    ax.plot([0.35, 0], [0, -1.25], 'g-', linewidth=2)   # s2-s4 (备份)
    ax.plot([-0.5, -1.15], [0, -1.5], 'k-', linewidth=1)  # s5-s3? (不在方案中)
    ax.plot([1.85, 0.35], [1.5, -1.25], 'k--', linewidth=1)  # s2-s4 backup

    # 客户端节点
    draw_host(-2.5, -3, 'client', '10.0.0.6')
    draw_host(-1, -3, 'host', '10.0.0.5')
    ax.plot([-2.5, -1.85], [-3, -3.25], 'k-', linewidth=1)
    ax.plot([-1, -1.85], [-3, -3.25], 'k-', linewidth=1)

    # 策略路由说明框
    props = dict(boxstyle='round', facecolor='wheat', alpha=0.8)
    ax.text(-4.5, -3.5,
            '策略路由规则:\n'
            '  1. 添加 backup 路由表 (id=200)\n'
            '  2. backup 表: 10.0.0.0/24 via 10.0.1.2 (s5)\n'
            '  3. ip rule: to 10.0.0.0/24 table backup priority 100\n'
            '  4. 主路径故障(loss=95%)时，流量自动走备份路径\n'
            '  5. 验证: ip rule show / ip route show table backup',
            fontsize=8, verticalalignment='top', bbox=props)

    # 图例
    ax.plot([], [], 'r--', linewidth=2, label='主路径 (故障, 95%丢包)')
    ax.plot([], [], 'g-', linewidth=2, label='备份路径 (正常, 低延迟)')
    ax.legend(loc='lower right', fontsize=9)

    plt.tight_layout()
    plt.savefig('topo_policy_routing.png', dpi=150, bbox_inches='tight')
    plt.close()
    print("策略路由故障切换拓扑已生成: topo_policy_routing.png")


if __name__ == '__main__':
    draw_star_topo()
    draw_cascaded_topo()
    draw_complex_hybrid_topo()
    draw_failover_topo()
    draw_ecmp_failover_topo()
    draw_policy_routing_topo()
