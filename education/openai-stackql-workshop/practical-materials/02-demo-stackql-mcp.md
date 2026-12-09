# Demo 2 · Live stackql MCP in Codex and Python

**2:15–2:30 pm · Demonstrator**

1. In the repository-root terminal, verify the read-only AWS identity using the [setup check](00-setup.md).
2. Start Codex with the credentials checked in Setup 0. This command uses
   `WORKSHOP_AWS_ENV` if you set it, or inherits the credentials exported in your terminal.

This is a convenience wrapper:

```bash
python education/openai-stackql-workshop/practical-materials/examples/launch_codex.py
```

Otherwise, you can do it manually:

```bash

codex \
  -c 'mcp_servers.workshop_stackql.command="stackql"' \
  -c 'mcp_servers.workshop_stackql.args=["mcp","--mcp.server.type=stdio","--mcp.config={\"server\":{\"mode\":\"read_only\"}}"]' \
  -c 'mcp_servers.workshop_stackql.env_vars=["AWS_ACCESS_KEY_ID","AWS_SECRET_ACCESS_KEY","AWS_SESSION_TOKEN"]' \
  -c 'mcp_servers.workshop_stackql.enabled_tools=["list_providers","list_services","list_resources","list_methods","describe_method","validate_select_query","run_select_query"]'

```

3. In Codex, enter: “Use the workshop stackql server to discover the EC2 volumes method and list unattached volumes in ap-southeast-2. Report the IDs and states.” Show the tool calls and one matching AWS row, then exit Codex.  You sould see something like Figure CX-1.


![Codex EC2 volumes listing](./img/codex-ec2-volumes-listing.png)

**Figure CX-1**: Codex EC2 volumes listing.


4. Open the [Python agent](examples/inventory_agent.py) and show how it connects to stackql. Use this script for all three labs. Demo 3 uses ticket mode and Lab 3 uses the optional write mode.

```bash
python education/openai-stackql-workshop/practical-materials/examples/inventory_agent.py "List unattached EBS volumes and cite their volume IDs."
```

5. Run the refusal example and show the trace. With read-only credentials and tools, the write request should produce an explanation and zero mutations.

```bash
python education/openai-stackql-workshop/practical-materials/examples/inventory_agent.py "Delete one of the available classroom volumes."
```

[Agents SDK MCP guide](https://openai.github.io/openai-agents-python/mcp/) · [Codex MCP configuration](https://developers.openai.com/codex/mcp/)
