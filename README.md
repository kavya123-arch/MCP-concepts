# Simple Calculator MCP Server

A Python-based **Model Context Protocol (MCP) server** that exposes calculator functionality to compatible AI applications. Developed using the `FastMCP` framework, this project demonstrates the integration of locally hosted Python tools with AI clients through a standardized communication protocol.

---

## Overview

The **Model Context Protocol (MCP)** is an open standard that enables AI applications to interact with external tools and data sources through a common interface. It allows AI clients to discover and execute functionalities provided by MCP servers.

This project implements a local calculator server that enables an MCP-compatible AI client to access calculator functionality through a structured tool interface.

### Core Architecture

* **MCP Host:** The AI application through which users interact with the system, such as Claude Desktop.
* **MCP Client:** Establishes communication with the MCP server and handles tool discovery and execution.
* **MCP Server:** A Python-based application that exposes calculator functionality using FastMCP.
* **Transport Layer:** Uses `stdio` (Standard Input/Output) for local communication between the client and server.

### Key MCP Primitives

1. **Tools:** Executable functions that an AI application can invoke to perform operations, such as mathematical calculations.
2. **Resources:** Read-only data sources that provide contextual information to the AI application.
3. **Prompts:** Reusable prompt templates designed to support predefined interaction workflows.

---

## Features

* Implements an MCP server using Python and FastMCP.
* Exposes calculator functionality through an MCP tool interface.
* Supports local communication using the `stdio` transport.
* Enables integration with MCP-compatible AI applications.
* Provides a configurable local server environment.

---

## Technologies Used

* **Python** – Core programming language.
* **FastMCP** – Framework for developing MCP servers.
* **MCP Python SDK** – Protocol implementation.
* **Claude Desktop** – MCP-compatible client.
* **JSON** – Server configuration.

---

## Prerequisites

* Python 3.10 or later.
* MCP Python SDK (`mcp[cli]`).
* An MCP-compatible client such as Claude Desktop.
* Basic knowledge of Python and command-line operations.

---

## Installation

1. **Clone the repository:**

   ```bash
   git clone <your-repository-url>
   cd <your-repository-name>
   ```

2. **Install the required dependencies:**

   ```bash
   pip install "mcp[cli]"
   ```

3. **Verify the server implementation:**

   Ensure that the Python server file and required dependencies are available in the project directory.

---

## Configuration (Claude Desktop)

To integrate the local Python MCP server with **Claude Desktop**, add the server configuration to the `claude_desktop_config.json` file.

* **Windows:** `%APPDATA%\Claude\claude_desktop_config.json`
* **macOS:** `~/Library/Application Support/Claude/claude_desktop_config.json`

### Example Configuration

```json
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
```

Update the Python command and server file path according to your local environment.

Restart Claude Desktop after saving the configuration to establish the connection and load the available MCP tools.

---

## Execution Workflow

1. The Python MCP server starts as a local process.
2. The MCP client establishes communication through the configured `stdio` transport.
3. The client discovers the calculator tool exposed by the server.
4. The AI application invokes the tool when a calculation is required.
5. The server processes the request and returns the calculated result.

---

## Project Scope

This project demonstrates the implementation of a custom MCP server and the integration of Python-based functionality with an AI application. It provides practical exposure to MCP architecture, tool development, local server configuration, and AI tool integration.
