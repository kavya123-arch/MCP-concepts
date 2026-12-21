Simple Calculator MCP Server
A Python-based Model Context Protocol (MCP) server that exposes calculator functionality to compatible AI applications. Built using the FastMCP framework, the project demonstrates how locally hosted Python tools can be integrated with an AI client through a standardized communication protocol.
Overview
The Model Context Protocol (MCP) is an open standard that enables AI applications to interact with external tools and data sources through a consistent interface. An MCP server makes selected functionality available to an MCP-compatible client, allowing the client to discover and invoke supported tools.

This project implements a local calculator server and demonstrates the integration of a custom Python tool with an MCP client.
Architecture
The implementation consists of the following components:
- MCP Host: The AI application through which the user interacts with the system.
- MCP Client: The component responsible for establishing communication with the MCP server and invoking its tools.
- MCP Server: The Python application that exposes calculator functionality using FastMCP.
- Transport: Local communication using the Standard Input/Output (stdio) transport.
Key Components of MCP
1. Tools: Executable functions that an AI application can invoke to perform operations. This project exposes calculator functionality as an MCP tool.
2. Resources: Read-only data or contextual information made available by an MCP server. Resource functionality is not the primary focus of this implementation.
3. Prompts: Reusable prompt templates that can support predefined interaction workflows. Custom prompts are not required for this implementation.
Features
- Implements an MCP server using Python and FastMCP.
- Exposes calculator functionality through an MCP tool interface.
- Supports local client-server communication using stdio.
- Provides an example of integrating custom tools with an MCP-compatible AI application.
- Uses a configurable local server setup.
Technologies Used
Technology	Purpose
Python	Server-side implementation
FastMCP	MCP server development
MCP Python SDK	Model Context Protocol support
Claude Desktop	Example MCP-compatible client
JSON	Client configuration
Prerequisites
- Python 3.10 or later
- MCP Python SDK
- An MCP-compatible client, such as Claude Desktop
- Access to a terminal or command prompt
Installation and Setup
1. Clone the Repository
git clone <repository-url>
cd <repository-directory>
Replace the placeholders with the repository URL and directory name.
2. Install Dependencies
Install the MCP Python SDK:
pip install "mcp[cli]"
3. Verify the Server File
Ensure that the project contains the Python server implementation (for example, server.py) and that the required dependencies are installed in the Python environment used to run it.
Client Configuration
To connect the local MCP server to Claude Desktop, update the claude_desktop_config.json configuration file.

Configuration file locations:
- Windows: %APPDATA%\Claude\claude_desktop_config.json
- macOS: ~/Library/Application Support/Claude/claude_desktop_config.json
Example Configuration
{
  "mcpServers": {
    "SimpleCalculator": {
      "command": "py",
      "args": [
        "-3.13",
        "C:\\Embedded\\MCP\\server.py"
      ]
    }
  }
}
Update the command and file path to match the Python environment and location of the server on your system.

After saving the configuration, restart Claude Desktop to allow the client to load the server and discover its available tools.
Execution Workflow
1. The Python MCP server is launched as a local process.
2. The MCP client establishes communication with the server through the configured stdio transport.
3. The client discovers the tools exposed by the server.
4. When calculator functionality is required, the AI application can invoke the corresponding MCP tool.
5. The server processes the tool request and returns the result to the client.
Project Scope
This project demonstrates the fundamentals of MCP server development and local tool integration. It provides a starting point for understanding how Python-based functionality can be exposed to AI applications through a standardized protocol.
