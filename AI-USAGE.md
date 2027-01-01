# AI Usage

## AI Tools I Used

Codex CLI: codex resume 01a2d137-4297-72f1-b50c-13fad7b7a990 (Decki's laptop only)

## The Challenge

### The Tenant Ledger Challenge

A multi-tenant money-movement platform where advisory firms record deposits, withdrawals, fees and transfers for their clients — and where bad data, duplicates and history must never break trust. Build the backend that fixes their problems.

### The Problem

The firm. Northbridge Advisory is one of several advisory firms that share your ledger platform. Each firm manages money movements (deposits, withdrawals, fees, transfers) for hundreds of its own clients. Clients are identified only by an opaque reference, never by name, and one firm must never see another firm's data.

Their problems today:

- Transactions arrive from custodians and spreadsheets in bulk, often re-sent after a failure, and sometimes with bad rows (negative amounts, unknown currencies, future dates, missing fields). The current process is all-or-nothing, so one bad row blocks the whole file.
- The same transaction is sometimes recorded twice, and nobody notices until a client's balance looks wrong.
- Advisors cannot quickly answer "what was this client's balance last quarter-end?"
- Compliance asks "who changed what, and when?" and nobody can answer.
- Staff make mistakes. Wrong entries must be corrected, but history cannot be rewritten or deleted.
- Analysts keep asking for monthly summaries (inflows, outflows, fees, net change), and the reports are slow on large clients.
- Support staff need to look a client's account up without being shown more data than they need.

### The Choice

I would implement a minimal support lookup endpoint that returns only a client's opaque reference and current balance. In a small FastAPI project, one read-only route with a restricted response model is the quickest focused feature to build and demonstrate within an hour. It avoids the extra data modeling and business rules needed for imports, deduplication, historical balances, audit trails, corrections, and monthly reports.

## AI Tasks

### Stage 1: Choose the problem to solve

1. Read the *The Challenge* section in the `AI-USAGE.md` file.
2. Which problem is the simplest to solve within an hour from now in this project? Write your choice and the reason behind it under the *The Choice* sub section under the *The Challenge* section in the `AI-USAGE.md` file.
3. For your information, we'll solve the problem by developing a FastAPI project.

### Stage 2: Develop the project

1. Review the current workspace. This is the repository where we'll develop the project. Just tell me what you got on the prompt, it's currently only the basic files.
2. Here are the details you should know about the project:
   - This project will use Python version 3.11.9, it's already installed, you can use the `python` command.
   - The `venv` folder is already in place.
   - I want the Swagger documentation to be placed on the root path (check `D:\rvt\repo\members-v2-be` for a reference).
   - Implement the most recommended approach for an API service development using FastAPI.
3. Ask me if there are any ambiguous tasks, and if it's clear, ask for my confirmation to proceed.
4. Clarification: Define a minimal in-memory example.
