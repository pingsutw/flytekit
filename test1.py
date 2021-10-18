from flytekit.core import context_manager
from flytekit.core.context_manager import ImageConfig, Image
from flytekit.remote import FlyteRemote
from flytekit import task, workflow, LaunchPlan

# remote = FlyteRemote.from_config("flyteexamples", "development")
# remote.with_overrides(image_config=ImageConfig(default_image="pingsutw/myapp:latest"))

remote = FlyteRemote(flyte_admin_url="localhost:30081",
                     insecure=True,
                     default_project="flyteexamples",
                     default_domain="development",
                     image_config=ImageConfig(Image(name="myapp", fqn="pingsutw", tag="latest")))


@task
def base_greet(name: str) -> (str, str):
    return name, name


@task
def base_add_question(greeting: str) -> str:
    return f"{greeting} How are you?"


@workflow
def base_wf(name: str) -> str:
    n1, n2 = base_greet(name=name)
    return base_add_question(greeting=n1)


# wf = remote.fetch_launch_plan(
#     name="test2.workflows.example.welcome", version="v1"
# )
# print(wf.id)

version = "v4"
print(type(base_add_question))
# exe = remote.register(base_greet, version=version)
# exe = remote.register(base_add_question, version=version)
# TODO: Register sub task
# TODO: Register base workflow with default launch plan
# exe = remote.register(base_wf)
# TODO: Should get latest version of base workflow
# wf = remote.fetch_workflow(name="__main__.base_wf", version="v6")
# print(base_wf.name)

# ctx = context_manager.FlyteContext.current_context()
# default_lp = LaunchPlan.get_default_launch_plan(ctx, base_wf)
# print(default_lp)
# exe = remote.register(default_lp, version="v2")

exe = remote.execute(base_wf, inputs={"name": "kevin"}, wait=True)
# print(f"http://localhost:30081/console/projects/{exe.id.project}/domains/{exe.id.domain}/executions/{exe.id.name}")
#
# fs = exe.outputs["o0"]
# model = exe.outputs["o1"]
# print(dir(fs))
# print(dir(model))
# print(fs.config)
