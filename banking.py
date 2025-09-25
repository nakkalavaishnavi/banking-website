<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>Banking Application</title>
  <style>
    body { font-family: Arial, sans-serif; background-color: #f4f4f4; padding: 20px; }
    .container { max-width: 600px; margin: auto; background: white; padding: 20px; border-radius: 8px; }
    h1 { text-align: center; }
    .form-group { margin-bottom: 15px; }
    label { display: block; margin-bottom: 5px; }
    input, select, button { width: 100%; padding: 10px; }
    .notification { margin-top: 20px; background: #e0ffe0; padding: 10px; border-radius: 5px; }
  </style>
</head>
<body>
  <div class="container">
    <h1>Banking Application</h1>

    <div class="form-group">
      <label for="accountType">Account Type</label>
      <select id="accountType">
        <option value="savings">Savings</option>
        <option value="fixed">Fixed Deposit</option>
        <option value="current">Current</option>
      </select>
    </div>

    <div class="form-group">
      <label for="amount">Amount</label>
      <input type="number" id="amount" placeholder="Enter amount">
    </div>

    <div class="form-group">
      <button onclick="deposit()">Deposit</button>
      <button onclick="withdraw()">Withdraw</button>
      <button onclick="transfer()">Transfer</button>
      <button onclick="undo()">Undo Last Transaction</button>
    </div>

    <div class="notification" id="notification">
      Notifications will appear here.
    </div>
  </div>

  <script>
    function deposit() {
      document.getElementById('notification').innerText = 'Deposit successful. Balance updated.';
    }

    function withdraw() {
      document.getElementById('notification').innerText = 'Withdrawal successful. Balance updated.';
    }

    function transfer() {
      document.getElementById('notification').innerText = 'Transfer completed. Balance updated.';
    }

    function undo() {
      document.getElementById('notification').innerText = 'Last transaction undone.';
    }
  </script>
</body>
</html>
