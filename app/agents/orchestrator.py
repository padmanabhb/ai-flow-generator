from app.agents.requirement_agent import run_requirement_agent
from app.agents.flow_agent import run_flow_agent
from app.agents.diagram_agent import run_diagram_agent

def generate_workflow(req):
    r = run_requirement_agent(req)
    f = run_flow_agent(r)
    d = run_diagram_agent(f)
    return {'requirement': r, 'flow': f, 'diagram': d}
