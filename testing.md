# Financial App Testing Instructions

This document outlines the steps to test the frontend and backend components of the financial portfolio management application.

## Backend Testing (FastAPI)

1.  **Start the FastAPI Application:**
    Navigate to the `financial-app/backend` directory in your terminal.

    **a. Create and Activate Conda Environment:**
    If you haven't already, create a Conda environment for the backend and activate it.
    ```powershell
    conda create -n financial-app-backend python=3.9 -y
    conda activate financial-app-backend
    pip install "fastapi[all]" "sqlalchemy" "uvicorn[standard]"
    ```
    If the environment already exists, just activate it:
    ```powershell
    conda activate financial-app-backend
    ```

    **b. Run the FastAPI Application:**
    With the Conda environment activated, run the following commands from the `financial-app` directory:
    ```powershell
    # Ensure you are in the 'financial-app' directory
    # If you changed directory to '.\backend' previously, you might need to go up one level first:
    # Set-Location -Path ..
    uvicorn backend.main:app --reload
    ```
    This will start the FastAPI server, typically on `http://127.0.0.1:8000`.

2.  **Access FastAPI Interactive Documentation (Swagger UI):**
    Open your web browser and go to `http://127.0.0.1:8000/docs`. Here you will find an interactive API documentation where you can test each endpoint directly.

3.  **Testing Endpoints:**
    *   **Create User:**
        -   Expand the `/users/` POST endpoint.
        -   Click "Try it out".
        -   Enter a sample `username` and `password` in the request body.
        -   Click "Execute".
        -   Verify that a new user is created and a `200 OK` response is received.
    *   **Read User:**
        -   Expand the `/users/{user_id}` GET endpoint.
        -   Click "Try it out".
        -   Enter the `id` of the user created in the previous step.
        -   Click "Execute".
        -   Verify that the user details are returned.
    *   **Create Account for User:**
        -   Expand the `/users/{user_id}/accounts/` POST endpoint.
        -   Click "Try it out".
        -   Enter the `user_id`.
        -   Provide `account_name`, `account_type` (e.g., "Savings", "Checking", "Brokerage"), and an initial `balance`.
        -   Click "Execute".
        -   Verify a new account is created and associated with the user.
    *   **Get Account Balance:**
        -   Expand the `/accounts/{account_id}/balance/` GET endpoint.
        -   Click "Try it out".
        -   Enter the `account_id` of an account you created.
        -   Click "Execute".
        -   Verify the current balance is displayed.
    *   **Deposit Funds:**
        -   Expand the `/accounts/{account_id}/deposit/` POST endpoint.
        -   Click "Try it out".
        -   Enter `account_id` and an `amount` to deposit.
        -   Click "Execute".
        -   Verify the balance increases and a success message is returned.
    *   **Transfer Funds:**
        -   Expand the `/accounts/{from_account_id}/transfer/{to_account_id}/` POST endpoint.
        -   Click "Try it out".
        -   Enter `from_account_id`, `to_account_id`, and `amount`.
        -   Click "Execute".
        -   Verify funds are transferred between accounts and balances are updated.
    *   **Pay Bill:**
        -   Expand the `/accounts/{account_id}/pay_bill/` POST endpoint.
        -   Click "Try it out".
        -   Enter `account_id`, `amount`, and `bill_description`.
        -   Click "Execute".
        -   Verify the bill is paid, account balance decreases, and a transaction is recorded.
    *   **View Transactions:** (You may need to create a new endpoint for this, or check the database directly for now if not implemented in API)

## Frontend Testing (HTML/JavaScript)

1.  **Open the `index.html` file:**
    Navigate to the `financial-app/frontend` directory and open the `index.html` file in your web browser. You can do this by right-clicking the file and choosing "Open with Live Server" (if you have the VS Code extension) or simply by dragging the file into your browser.

2.  **Verify Console Output:**
    Open your browser's developer console (usually by pressing F12 or right-clicking and selecting "Inspect" then going to the "Console" tab).
    You should see the message: `Financial App Frontend Loaded`.

3.  **Future Frontend Development and Testing:**
    As the frontend is developed with a JavaScript framework and integrates with the backend, you will perform the following:
    *   **User Interface Interaction:** Test all UI components for correct rendering and responsiveness.
    *   **Client-Side Routing:** Verify that navigation between different sections of the app (e.g., dashboard, account details) works correctly.
    *   **Data Display:** Ensure that account balances, transaction lists, and user information fetched from the backend are displayed accurately.
    *   **Form Submissions:** Test all forms (e.g., deposit, transfer, pay bill, create user, create account) to ensure they correctly send data to the backend and handle responses.
    *   **Error Handling:** Verify that the frontend gracefully handles errors returned by the backend (e.g., insufficient funds, invalid input).
    *   **Session Management:** Test user login/logout, session token handling, and protected routes.

**Note:** This `testing.md` file will be updated as the frontend and backend development progresses to include more detailed and automated testing instructions.