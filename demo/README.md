# Demo

Runs the real order system from [`src/warehouse_system.py`](../src/warehouse_system.py) without a Q-Arm. [`run_demo.py`](run_demo.py) replaces the arm and the barcode scanner with simple stand-ins, so you see each arm command as text.

It shows the software only. It doesn't simulate gripping.

## Run it

You need Python 3. From the main project folder:

```
pip install -r requirements.txt
python demo/run_demo.py --auto
```

`--auto` plays a sample order. Leave it out to type your own:

```
python demo/run_demo.py
```

Products you can scan: `Sponge` `Bottle` `Rook` `D12` `WitchHat` `Bowl`. Separate them with spaces and match the capital letters. The prices in [`products.csv`](products.csv) are made-up sample values.

Accounts and orders are deleted when the demo ends.

## What you'll see

These images show the output of `--auto`.

### 1. Sign up and log in

A new user is sent to sign up. The weak password is rejected, and the second one is accepted.

![Sign up and login output](screenshots/1-sign-up-and-login.png)

### 2. Pick and pack

The order includes a product that doesn't exist, so it is skipped with a warning. The sponge and rook are packed.

![Arm commands for two items](screenshots/2-picking-items.png)

### 3. Receipt

![Receipt with subtotal, discount, tax and total](screenshots/3-receipt.png)

### 4. Order history

After a second order, the program adds up everything the customer bought.

![Order history with quantities](screenshots/4-order-history.png)

## On the real arm

![The printed gripper mounted on the Q-Arm](../photos/final-gripper.jpg)

On the hardware, the Q-Arm environment supplies `arm` and `scan_barcode()`, and `products.csv` has to be in the folder you run from.
