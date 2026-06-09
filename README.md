# 🌀 DFA Maze Game

An interactive Automata theory-based maze game built with Streamlit. Players navigate through a 10-state Deterministic Finite Automaton (DFA) using a 3-character input alphabet (`a`, `b`, `c`) to find a path from the start state to the final accepting state.

## 🚀 Features

- **10-State DFA Navigation**: Traverse states $q_0$ through $q_9$.
- **Interactive UI**: Standard buttons to input symbols (`a`, `b`, `c`) and dynamically see state updates.
- **Dynamic Transition Graph**: Live rendering of the DFA graph using Graphviz, highlighting start and final states.
- **Transition History**: Chronological log of steps taken during the game.
- **Acceptance Validation**: Verify if the accumulated input string is accepted by the DFA.
- **Reset functionality**: Reset the game state at any point to try a different path.

---

## 🛠️ Tech Stack

- **Core Logic**: Python
- **Frontend / Framework**: [Streamlit](https://streamlit.io/)
- **Visualization**: Graphviz

---

## 🎮 How to Play

1. Start at the initial state **$q_0$**.
2. Press the buttons **Input 'a'**, **Input 'b'**, or **Input 'c'** to move to the next state based on the DFA's transition rules.
3. Your current state, input string, and path history will be displayed in real time.
4. Try to reach the final accepting state: **$q_9$**.
5. Once you believe you have reached the goal, click **Check Acceptance** to see if your sequence successfully solved the maze!

---

## 💻 Local Setup & Execution

### Prerequisites

Make sure you have Python installed on your system. You also need to install Graphviz on your machine to render the DFA graph.
- **Windows**: Install Graphviz via [winget](https://learn.microsoft.com/en-us/windows/package-manager/winget/) (`winget install Graphviz`) or download the installer from [Graphviz Downloads](https://graphviz.org/download/). Make sure it is added to your system's PATH.
- **macOS**: `brew install graphviz`
- **Linux**: `sudo apt-get install graphviz`

### Installation

1. Clone this repository (or navigate to your project folder).
2. Install the required Python packages:
   ```bash
   pip install streamlit graphviz
   ```

### Running the App

Run the following command in your terminal to launch the Streamlit app:
```bash
streamlit run dfa_mazeee.py
```
This will open the game in your default browser at `http://localhost:8501`.
