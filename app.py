from flask import Flask, send_file, redirect
from PIL import Image, ImageDraw
import io

app = Flask(__name__)

# Game State
snake = [(5, 5), (5, 6), (5, 7)]
direction = "UP"
apple = (2, 2)
grid_size = 10
cell_size = 20

def draw_game():
    # Create a blank black image
    img = Image.new('RGB', (grid_size * cell_size, grid_size * cell_size), color='black')
    canvas = ImageDraw.Draw(img)

    # Draw Apple (Red)
    canvas.rectangle([apple[0]*cell_size, apple[1]*cell_size, 
                      (apple[0]+1)*cell_size-1, (apple[1]+1)*cell_size-1], fill='red')

    # Draw Snake (Green)
    for segment in snake:
        canvas.rectangle([segment[0]*cell_size, segment[1]*cell_size, 
                          (segment[0]+1)*cell_size-1, (segment[1]+1)*cell_size-1], fill='green')
    
    # Save to buffer
    img_io = io.BytesIO()
    img.save(img_io, 'GIF')
    img_io.seek(0)
    return img_io

@app.route('/screen.gif')
def screen():
    return send_file(draw_game(), mimetype='image/gif', cache_timeout=0)

@app.route('/move/<dir>')
def move(dir):
    global snake, direction
    # Update logic (Simplified: moves head one step)
    head_x, head_y = snake[0]
    if dir == 'up': head_y -= 1
    elif dir == 'down': head_y += 1
    elif dir == 'left': head_x -= 1
    elif dir == 'right': head_x += 1
    
    # Insert new head, pop tail
    snake.insert(0, (head_x % grid_size, head_y % grid_size))
    snake.pop()
    
    # Redirect back to your AO3 work URL
    return redirect("https://archiveofourown.org/works/YOUR_WORK_ID#game")

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
