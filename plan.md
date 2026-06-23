Project Abstract:
This financial portfolio management app will aggregate data from multiple financial accounts such as brokerage accounts, crypto wallets, and bank portals so users can transfer funds, check account balances and provide payment services. 
The app will execute the 5 main functions of online banking portals: viewing account balance, depositing cheques, transfer money between accounts, pay bills and view brokerage account balances. 

Architectural Stack & System Components:
The application implements a classic Client-Server Architecture utilizing a stateless communication layer.
[HTML] <───(HTTP REST / JSON)───> [FastAPI Application Server] <───► [Postgre SQL]

1. The Presentation Layer (HTML)
•	Role: Client-side user interface and state management.
•	Core Mechanics: Implements a single-page application (SPA) architecture utilizing client-side routing. It handles dynamic state mutation during CRUD operations, manages session tokens, and maps structured JSON response payloads into responsive UI components.
2. The Application Server (FastAPI)
•	Role: Business logic execution, input validation, and API routing.
•	Core Mechanics: Leverages Python’s asynchronous (async/await) ecosystem to expose a high-performance RESTful API. It enforces structural data validation on inbound HTTP request bodies using Pydantic schemas and manages routing authentication boundaries.
3. The Persistence Layer (SQLite relational database)
•	Role: Structured data storage and relational persistence.
•	Core Mechanics: Implements a localized, relational database model using an Object-Relational Mapper (ORM) like SQLAlchemy. It enforces referential data integrity through strict foreign key constraints.

