New-Item -ItemType Directory -Path .\referencias -Force | Out-Null
if (-not (Test-Path .\referencias\test-skills)) { git clone https://github.com/agentmantis/test-skills.git .\referencias\test-skills }
if (-not (Test-Path .\referencias\qa-skills)) { git clone https://github.com/fishzjp/qa-skills.git .\referencias\qa-skills }
if (-not (Test-Path .\referencias\software-tester-skills)) { git clone https://github.com/mejbaurbahar/software-tester-skills.git .\referencias\software-tester-skills }
if (-not (Test-Path .\referencias\agent-skills)) { git clone https://github.com/automata-network/agent-skills.git .\referencias\agent-skills }
