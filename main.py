import streamlit as st

# Initialize session state
if 'board' not in st.session_state:
    st.session_state.board = [[' ' for _ in range(3)] for _ in range(3)]
if 'game_over' not in st.session_state:
    st.session_state.game_over = False
if 'message' not in st.session_state:
    st.session_state.message = ""

# Functions
def check_win(board, player):
    for row in board:
        if all([cell == player for cell in row]):
            return True
    for col in range(3):
        if all([board[row][col] == player for row in range(3)]):
            return True
    if all([board[i][i] == player for i in range(3)]) or all([board[i][2-i] == player for i in range(3)]):
        return True
    return False

def check_draw(board):
    return all([cell != ' ' for row in board for cell in row])

def ai_move(board):
    for player in ['O', 'X']:
        for i in range(3):
            for j in range(3):
                if board[i][j] == ' ':
                    board[i][j] = player
                    if check_win(board, player):
                        if player == 'O':
                            return
                        else:
                            board[i][j] = 'O'
                            return
                    board[i][j] = ' '
    for i in range(3):
        for j in range(3):
            if board[i][j] == ' ':
                board[i][j] = 'O'
                return

def reset_game():
    st.session_state.board = [[' ' for _ in range(3)] for _ in range(3)]
    st.session_state.game_over = False
    st.session_state.message = ""

# Streamlit UI
st.title("Tic-Tac-Toe AI 🎮")

if st.button("Restart Game"):
    reset_game()

if not st.session_state.game_over:
    cols = st.columns(3)
    for i in range(3):
        for j in range(3):
            if cols[j].button(st.session_state.board[i][j], key=f"{i}-{j}") and st.session_state.board[i][j] == ' ':
                st.session_state.board[i][j] = 'X'
                if check_win(st.session_state.board, 'X'):
                    st.session_state.message = "🎉 You Win!"
                    st.session_state.game_over = True
                elif check_draw(st.session_state.board):
                    st.session_state.message = "🤝 It's a Draw!"
                    st.session_state.game_over = True
                else:
                    ai_move(st.session_state.board)
                    if check_win(st.session_state.board, 'O'):
                        st.session_state.message = "💻 AI Wins!"
                        st.session_state.game_over = True
                    elif check_draw(st.session_state.board):
                        st.session_state.message = "🤝 It's a Draw!"
                        st.session_state.game_over = True

# Display board
for row in st.session_state.board:
    st.write("|".join(row))

# Display message
if st.session_state.message:
    st.subheader(st.session_state.message)
                      
