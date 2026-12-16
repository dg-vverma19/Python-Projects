# Python Projects

I use these small projects to explore how Python handles numerical calculations, machine learning, and conversational interfaces. Each script runs independently.

## [Housing price regression](first_model.py)

I trained a linear regression model to predict median home values from the [Boston Housing dataset](https://raw.githubusercontent.com/dataprofessor/data/refs/heads/master/BostonHousing.csv). The script downloads the CSV, holds out 20% of the rows for testing, and prints two evaluation metrics.

| Split | Mean squared error | R² |
| --- | ---: | ---: |
| Training | 21.65 | 0.734 |
| Test | 23.62 | 0.756 |

These results use a single split with `random_state=100`. The dataset is historical, so this exercise does not estimate current property values.

## [3D vector calculator](numPy.py)

Enter two three-dimensional vectors using integer coordinates. Choose **A** to add, **S** to subtract, **M** to multiply one vector by a scalar, or **Q** to quit. Use uppercase letters.

For example, adding `[1, 2, 3]` and `[4, 5, 6]` produces `[5, 7, 9]`.

## Run the numerical projects

Open a terminal in the repository folder. The regression script requires internet access to download the CSV.

```sh
python -m pip install -r requirements.txt
python numPy.py
python first_model.py
```

## [Swamp Chat](shrek_bot.py)

A local Flask app that uses Gemini to answer questions in Shrek’s voice. The [chat interface](templates/index.html) includes suggested prompts, keyboard shortcuts and a clear button. Messages remain visible until you clear the page or reload. Each request sends only the current question and the character instructions.

### Start the chatbot

1. Install the dependencies above. Python 3.12 was used for testing.
2. Create a file called `.env` beside `shrek_bot.py`. Use the following format with your own Gemini API key.

```dotenv
API_KEY=your_key_here
```

3. Run `python shrek_bot.py` and open [localhost:5000](http://127.0.0.1:5000/).
4. Type a question and press Enter to send. Shift + Enter adds a line break.

Keep the key on your computer and exclude `.env` from uploads. The server uses Google's `google-genai` SDK and defaults to `gemini-3.5-flash-lite`. To select another model available to your account, add a `GEMINI_MODEL` entry to `.env` and restart the server. The chat page opens without a key, but replies require API access.
