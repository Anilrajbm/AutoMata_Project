import streamlit as st
import graphviz

st.set_page_config(page_title="🌀 DFA Maze Game - 10 States with 3 Inputs")

# --- Define DFA ---
dfa = {
    'states': [f'q{i}' for i in range(10)],
    'alphabet': ['a', 'b', 'c'],
    'start_state': 'q0',
    'final_states': ['q9'],
    'transitions': {
        'q0': {'a': 'q1', 'b': 'q2', 'c': 'q3'},
        'q1': {'a': 'q4', 'b': 'q5', 'c': 'q6'},
        'q2': {'a': 'q3', 'b': 'q6', 'c': 'q7'},
        'q3': {'a': 'q0', 'b': 'q8', 'c': 'q4'},
        'q4': {'a': 'q9', 'b': 'q1', 'c': 'q2'},
        'q5': {'a': 'q6', 'b': 'q3', 'c': 'q0'},
        'q6': {'a': 'q5', 'b': 'q7', 'c': 'q8'},
        'q7': {'a': 'q8', 'b': 'q9', 'c': 'q1'},
        'q8': {'a': 'q2', 'b': 'q4', 'c': 'q5'},
        'q9': {'a': 'q6', 'b': 'q0', 'c': 'q3'},
    }
}

# --- Session State Init ---
if 'current_state' not in st.session_state:
    st.session_state.current_state = dfa['start_state']
if 'input_string' not in st.session_state:
    st.session_state.input_string = ""
if 'path' not in st.session_state:
    st.session_state.path = []

# --- Input Handler ---
def handle_input(symbol):
    curr = st.session_state.current_state
    if symbol in dfa['transitions'][curr]:
        next_state = dfa['transitions'][curr][symbol]
        st.session_state.input_string += symbol
        st.session_state.path.append((curr, symbol, next_state))
        st.session_state.current_state = next_state

# --- UI Header ---
st.title("🌀 DFA Maze Game")
st.markdown("Navigate through a 10-state DFA using inputs: *a, **b, or **c*.")

# --- Current Info ---
st.subheader(f"📍 Current State: {st.session_state.current_state}")
st.markdown(f"✅ Final States: {dfa['final_states']}")
st.markdown(f"🧾 Input String: {st.session_state.input_string}")

# --- Input Buttons using Callbacks ---
cols = st.columns(3)
for i, symbol in enumerate(dfa['alphabet']):
    with cols[i]:
        st.button(f"➤ Input '{symbol}'", on_click=handle_input, args=(symbol,))

# --- Acceptance Check ---
if st.button("✅ Check Acceptance"):
    if st.session_state.current_state in dfa['final_states']:
        st.success("🎉 Accepted by DFA!")
    else:
        st.error("❌ Rejected by DFA.")

# --- Reset Button ---
if st.button("🔄 Reset Game"):
    st.session_state.current_state = dfa['start_state']
    st.session_state.input_string = ""
    st.session_state.path = []

# --- DFA Graph ---
def render_dfa(dfa):
    dot = graphviz.Digraph()
    for state in dfa['states']:
        if state in dfa['final_states']:
            dot.node(state, shape='doublecircle')
        else:
            dot.node(state)
    dot.node('', shape='none')
    dot.edge('', dfa['start_state'])
    for state, trans in dfa['transitions'].items():
        for symbol, next_state in trans.items():
            dot.edge(state, next_state, label=symbol)
    return dot

st.subheader("🧭 DFA Graph")
st.graphviz_chart(render_dfa(dfa))

# --- Transition History ---
if st.session_state.path:
    st.subheader("📜 Transition History")
    for i, step in enumerate(st.session_state.path):
        st.write(f"{i+1}. {step[0]} --{step[1]}--> {step[2]}")