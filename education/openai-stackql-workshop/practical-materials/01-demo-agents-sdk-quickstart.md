# Demo 1 · Build an agent with one function tool

**1:45–2:00 pm · Demonstrator and student code-along**

This is the first item in the workshop's **main flow**. Complete the numbered
demos and student labs in the order listed in the
[practical materials](README.md); they are the primary workshop content, not
optional exercises.

1. Open a terminal at the repository root and activate .venv from the [setup check](00-setup.md).
   Before continuing to Demo 2, complete the
   [AWS SSO sign-in and credential instructions](sso.md).
2. Open the checked-in [quickstart](examples/quickstart.py). Walk through the agent, run it, and show the model response.

```bash
python education/openai-stackql-workshop/practical-materials/examples/quickstart.py
```

3. Open the [version with a function tool](examples/quickstart_with_tool.py). Walk through the added tool, run it, and ask the class which part returned the instance data.

```bash
python education/openai-stackql-workshop/practical-materials/examples/quickstart_with_tool.py
```

4. The answer should identify `demo-01`. After the script exits, open the [OpenAI Platform Traces page](https://platform.openai.com/traces). Select the project associated with your API key and open the most recent **Workshop quickstart** trace. Expand the entries to show the model requesting `list_instances`, the function returning the sample inventory, and the model producing its final answer.


![Trace listing](./img/trace-list.png)

**Figure TL-1**: Trace listing.

---

![Trace detail](./img/trace-detail.png)

**Figure TD-1**: Trace detail.

---

[Agents SDK quickstart](https://openai.github.io/openai-agents-python/quickstart/)

**Next in the main flow:** [Demo 2 · stackql MCP in Codex and Python](02-demo-stackql-mcp.md).
