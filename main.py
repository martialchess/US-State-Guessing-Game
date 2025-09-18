import turtle as t
import csv
import pandas as pd

screen = t.Screen()
screen.title("U.S. States Game")
image = "blank_states_img.gif"
screen.addshape(image)

t.shape(image)
writer = t.Turtle()
writer.hideturtle()
writer.penup()


data = pd.read_csv("50_states.csv")
all_states = set(data.state.to_list())
state_coordinates = data.set_index('state').T.to_dict('list')
guessed_states = []
score = 0

while len(guessed_states) < 50:
    title_text = f"{len(guessed_states)}/50 states correct"
    guess = screen.textinput(
        title=title_text, 
        prompt="What's another state's name?"
    ).title()
    # Handle cancel (user clicks "Cancel")
    if guess is None:
        break

    guess = guess.title()

    if guess == "Exit":
        missing_states = []
        for state in all_states:
            if state not in guessed_states:
                missing_states.append(state)
        new_data = pd.DataFrame(missing_states)
        new_data.to_csv("states_to_learn.csv")
        break
    if guess in all_states and guess not in guessed_states:
        coords = state_coordinates[guess]
        x_pos = coords[0]
        y_pos = coords[1]

        writer.goto(x_pos, y_pos)
        writer.write(guess, align="center", font=("Arial", 12, "normal"))

        guessed_states.append(guess)

        score += 1
    else:
        # wrong guess -> re-ask with error prompt
        guess = screen.textinput(
            title=title_text,
            prompt="Incorrect! Try again. What's another state's name?"
        )
        if guess is None or guess.title() == "Exit":
            break

data_dict = {
    "States to Learn": []
}




screen.exitonclick()