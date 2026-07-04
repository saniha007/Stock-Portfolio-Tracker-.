def main():
    # 1. Hardcoded dictionary for current stock prices
    STOCK_PRICES = {
        "AAPL": 180.0,
        "TSLA": 250.0,
        "MSFT": 420.0,
        "AMZN": 175.0,
        "NVDA": 120.0
    }
    
    portfolio = {}
    total_value = 0.0
    
    print("--- 📈 Welcome to Your Stock Portfolio Tracker 📉 ---")
    print("Available stocks in system:", ", ".join(STOCK_PRICES.keys()))
    print("Type 'done' when you are finished entering stocks.\n")
    
    # 2. User Input Loop
    while True:
        ticker = input("Enter stock ticker symbol (e.g., AAPL): ").strip().upper()
        
        if ticker == 'DONE':
            break
            
        if ticker not in STOCK_PRICES:
            print(f"❌ Sorry, we don't have pricing data for '{ticker}'. Try: {', '.join(STOCK_PRICES.keys())}")
            continue
            
        try:
            quantity = int(input(f"How many shares of {ticker} do you own? "))
            if quantity < 0:
                print("❌ Quantity cannot be negative.")
                continue
        except ValueError:
            print("❌ Invalid input. Please enter a whole number for shares.")
            continue
            
        # Add or update the quantity in our portfolio
        portfolio[ticker] = portfolio.get(ticker, 0) + quantity
        print(f"✅ Added {quantity} shares of {ticker}.\n")

    # 3. Arithmetic & Output Logic
    if not portfolio:
        print("\nYour portfolio is empty. Exiting.")
        return

    print("\n" + "="*35)
    print(f"{'STOCK':<8}{'SHARES':<10}{'PRICE':<10}{'VALUE':<10}")
    print("="*35)
    
    # Track lines to write to the file later
    file_lines = ["--- Stock Portfolio Report ---\n"]
    
    for ticker, shares in portfolio.items():
        price = STOCK_PRICES[ticker]
        stock_value = shares * price
        total_value += stock_value
        
        # Display to console
        print(f"{ticker:<8}{shares:<10}${price:<9.2f}${stock_value:<9.2f}")
        # Append to our file buffer
        file_lines.append(f"{ticker}: {shares} shares @ ${price:.2f} = ${stock_value:.2f}\n")
        
    print("="*35)
    print(f"Total Portfolio Value: ${total_value:,.2f}")
    print("="*35)
    
    file_lines.append(f"\nTotal Portfolio Value: ${total_value:,.2f}\n")
    
    # 4. File Handling (Saving the results)
    save_choice = input("\nWould you like to save this summary to a file? (y/n): ").strip().lower()
    if save_choice == 'y':
        filename = "portfolio_summary.txt"
        with open(filename, "w") as file:
            file.writelines(file_lines)
        print(f"💾 Report successfully saved to '{filename}'!")
    else:
        print("Report not saved.")

if __name__ == "__main__":
    main()
    