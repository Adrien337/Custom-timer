# Custom Timer
A customizable countdown timer built with Python and Tkinter, featuring a unique random-event mode that makes every countdown unpredictable.

## Features
* Custom duration – Set the countdown duration in minutes.
* Dynamic window – The window automatically adjusts its dimensions to fit the timer.
* Weird Mode – Enable random events that modify the timer while it is running.
* Lightweight – Built using Python's standard libraries.
* Custom appearance – Change the font, font size, text color and background color.

### Weird Mode
Weird Mode makes the timer unpredictable by introducing random events during the countdown.

When enabled, the following events can occur:

| Event | Probability | Effect |
| --- | :---: | --- |
| Time dilation | 1% | Each second takes twice as long. |
| Time acceleration | 1% | Each second takes half as long. |
| Timer doubling | 5% | Doubles the remaining time. |
| Timer halving | 5% | Halves the remaining time. |
| Freeze | 5% | Pauses the countdown for 5 seconds. |
| Reset | 1% | Resets the timer to its original duration. |

Probabilities are evaluated on each timer update.

## Installation
Requirements  
* Python 3.x  
* Tkinter (usually included with Python)

### Clone the repository

```bash
git clone https://github.com/Adrien337/Custom-timer.git
cd Custom-timer
```

### Usage

Run the main script:

```bash
python main.py
```

By default, the timer starts at 20 minutes with Weird Mode disabled.

### Customization

You can create your own timer by importing the timer module.

```python
import timer

timer.Timer(
    timer=20,
    timer_size=20,
    timer_font="Helvetica",
    timer_color="#29C051",
    timer_background="#000000",
    weird=True
)
```

 ### Available parameters :
| Parameter	| Type | Default | Description |
| --- | --- | --- | --- |
| timer | int | Required | Countdown duration in minutes. |
| timer_size | int | 20 | Timer font size multiplier.
| timer_font | str | "Helvetica" | Font family.
| timer_color | str | "#29C051" | Timer text color (hexadecimal).
| timer_background | str | "#000000" | Window background color (hexadecimal).
| weird | bool | False | Enables or disables Weird Mode.

### Custom appearance:

```python
timer.Timer(
    timer=15,
    timer_font="Arial",
    timer_color="#FF5733",
    timer_background="#202020",
    weird=False
)
```

## Project Structure
```text
Custom-timer/
├── main.py       # Main entry point
├── timer.py      # Timer implementation
└── README.md     # Project documentation
```
## Technologies
* Python – Main programming language.
* Tkinter – Graphical user interface.
* Random – Random event generation.
* Time – Time-related operations.
