import os
from mininet.net import Containernet
from mininet.node import Controller
from mininet.cli import CLI
from mininet.link import TCLink
from mininet.log import setLogLevel
from dotenv import load_dotenv

load_dotenv()
setLogLevel('info')

OPENAI_API_KEY=os.getenv("OPENAI_API_KEY", "")
OPENAI_MODEL_NAME=os.getenv("OPENAI_MODEL_NAME", "")
OPENAI_API_BASE=os.getenv("OPENAI_API_BASE", "")

def fix_hosts(node):
    node.cmd("echo '10.0.0.2 arith' >> /etc/hosts")
    node.cmd("echo '10.0.0.3 web' >> /etc/hosts")
    node.cmd("echo '10.0.0.4 ari' >> /etc/hosts")
    node.cmd("echo '10.0.0.5 host' >> /etc/hosts")
    node.cmd("echo '10.0.0.6 client' >> /etc/hosts")

def configure_ovs_off(net):
    print("*** Configuring OVS Fast Failover Group Tables")
    s1 = net.getNodeByName('s1')

    port_main = s1.ports[s1.intf('s1-eth1')]
    port_backup = s1.ports[s1.intf('s1-eth2')]

    s1.cmd('ovs-vsctl set bridge s1 protocols=OpenFlow13')
    s1.cmd('ovs-ofctl -O OpenFlow13 del-flows s1')
    s1.cmd('ovs-ofctl -O OpenFlow13 del-groups s1')

    group_cmd = (
        f'ovs-ofctl -O OpenFlow13 add-group s1 '
        f'"group_id=1,type=ff,'
        f'bucket=watch_port={port_main},actions=output:{port_main},'
        f'bucket=watch_port={port_backup},actions=output:{port_backup}"'
    )
    s1.cmd(group_cmd)

    s1.cmd('ovs-ofctl -O OpenFlow13 add-flow s1 "priority=100,ip,nw_dst=10.0.0.0/24,actions=group:1"')
    s2 = net.getNodeByName('s2')
    s2.cmd('ovs-vsctl set bridge s2 stp_enable=true') 
    print(f"*** FF Configured: Main Port({port_main}), Backup Port({port_backup})")

net = Containernet(controller=Controller)
net.addController('c0')
s1 = net.addSwitch('s1')  # 用户核心交换机
nat = net.addNAT(name='nat0', connect=s1)
nat.configDefault()

print("*** Adding MCP Experiment Containers")
# 算术服务容器
math_env = {"PYTHONUNBUFFERED": "1", "PYTHONDONTWRITEBYTECODE": "1", "ARITHMETIC_SERVER_HOST": "0.0.0.0"}
arith = net.addDocker('arith', ip='10.0.0.2', dimage="mcp_exp3-arithmetic_server:latest", environment=math_env)
# Web构建代理
web_env = {"PYTHONUNBUFFERED": "1", "PYTHONDONTWRITEBYTECODE": "1", "OPENAI_API_KEY": OPENAI_API_KEY, "OPENAI_MODEL_NAME": OPENAI_MODEL_NAME, "OPENAI_API_BASE": OPENAI_API_BASE, "WEBSITE_BUILDER_AGENT_URL": "http://web:10000", "HTTP_PROXY": "http://10.0.2.15:7890", "HTTPS_PROXY": "http://10.0.2.15:7890", "NO_PROXY": "localhost,127.0.0.1,10.0.0.0/8,arith,web,host,ari"}
web = net.addDocker('web', ip='10.0.0.3', dimage="mcp_exp3-website_builder_agent:latest", environment=web_env)
# 算术代理
ari_env = {"PYTHONUNBUFFERED": "1", "PYTHONDONTWRITEBYTECODE": "1", "OPENAI_API_KEY": OPENAI_API_KEY, "OPENAI_MODEL_NAME": OPENAI_MODEL_NAME, "OPENAI_API_BASE": OPENAI_API_BASE, "ARITHMETIC_AGENT_URL": "http://ari:10002", "HTTP_PROXY": "http://10.0.2.15:7890", "HTTPS_PROXY": "http://10.0.2.15:7890", "NO_PROXY": "localhost,127.0.0.1,10.0.0.0/8,arith,web,host,ari"}
ari = net.addDocker('ari', ip='10.0.0.4', dimage="mcp_exp3-arithmetic_agent:latest", environment=ari_env)
# 主机代理
host_env = {"PYTHONUNBUFFERED": "1", "PYTHONDONTWRITEBYTECODE": "1", "OPENAI_API_KEY": OPENAI_API_KEY, "OPENAI_MODEL_NAME": OPENAI_MODEL_NAME, "OPENAI_API_BASE": OPENAI_API_BASE, "HOST_AGENT_URL": "http://host:10001", "HTTP_PROXY": "http://10.0.2.15:7890", "HTTPS_PROXY": "http://10.0.2.15:7890", "NO_PROXY": "localhost,127.0.0.1,10.0.0.0/8,arith,web,host,ari"}
host = net.addDocker('host', ip='10.0.0.5', dimage="mcp_exp3-host_agent:latest", environment=host_env)
# 客户端
client_env = {"PYTHONUNBUFFERED": "1", "PYTHONDONTWRITEBYTECODE": "1", "NO_PROXY": "localhost,127.0.0.1,10.0.0.0/8,arith,web,host,ari"}
client = net.addDocker('client', ip='10.0.0.6', dimage="mcp_exp3-cmd_client:latest", environment=client_env)

print("*** Creating Network Topology")

# 原有拓扑（完整保留）
def build_star_topo(net):
    for node in [arith, web, ari, host, client]:
        net.addLink(node, s1)

def build_cascaded_topo(net):
    s2 = net.addSwitch('s2')
    net.addLink(client, s1)
    net.addLink(host, s1)
    net.addLink(ari, s2)
    net.addLink(arith, s2)
    net.addLink(web, s2)
    net.addLink(s1, s2)

def build_complex_hybrid_topo(net):
    s2 = net.addSwitch('s2')
    s3 = net.addSwitch('s3')
    s4 = net.addSwitch('s4')
    net.addLink(s1, s2)
    net.addLink(s3, s1)
    net.addLink(s4, s2)
    net.addLink(client, s3)
    net.addLink(host, s3)
    net.addLink(ari, s4)
    net.addLink(arith, s4)
    net.addLink(web, s4)

def build_sdn_failover_topo(net):
    s2 = net.addSwitch('s2')
    s3 = net.addSwitch('s3')
    s4 = net.addSwitch('s4')
    s5 = net.addSwitch('s5')
    s6 = net.addSwitch('s6')

    net.addLink(s1, s2, cls=TCLink, delay='300ms', loss=10)
    net.addLink(s1, s5, cls=TCLink, delay='1ms')
    net.addLink(s5, s6, cls=TCLink, delay='1ms')
    net.addLink(s6, s2, cls=TCLink, delay='1ms')

    net.addLink(s3, s1)
    net.addLink(s4, s2)
    net.addLink(client, s3)
    net.addLink(host, s3)
    net.addLink(ari, s4)
    net.addLink(arith, s4)
    net.addLink(web, s4)

build_sdn_failover_topo(net)
net.addLink(s1, nat)
print("*** Starting network")
net.start()

for n in [arith, web, host, client, ari]:
    fix_hosts(n)

configure_ovs_off(net)

print("*** Connect Success! Please start your programs now.")
print("1. docker exec -it mn.arith bash -> python ./mcp/servers/arithmetic_server/arithmetic_server.py")
print("2. docker exec -it mn.web bash -> python -m agents.website_builder_simple --host 0.0.0.0 --port 10000")
print("3. docker exec -it mn.ari bash -> python -m agents.arithmetic_agent --host 0.0.0.0 --port 10002")
print("4. docker exec -it mn.host bash   -> python -m agents.host_agent --host 0.0.0.0 --port 10001")
print("5. docker exec -it mn.client bash    -> python -m app.cmd.cmd --agent http://host:10001\n")
CLI(net)
net.stop()
