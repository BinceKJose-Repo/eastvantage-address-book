# Address Book API

GitHub repository:  
[https://github.com/BinceKJose-Repo/eastvantage-address-book.git](https://github.com/BinceKJose-Repo/eastvantage-address-book)

---

## How to Execute the App

Follow these exact terminal commands after cloning the repo:

```bash
# Clone the repo
git clone https://github.com/BinceKJose-Repo/eastvantage-address-book.git
cd eastvantage-address-book

# Create and activate virtual environment (Linux/Mac)
python3 -m venv venv
source venv/bin/activate

# Or on Windows CMD
# python -m venv venv
# venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run the FastAPI server
uvicorn main:app --reload
