import pygame
import paho.mqtt.client as mqtt
import sys

BROKER = "broker.hivemq.com"
TOPIC = "restumertua/automind/control/final_cv"
current_command = "STOP"

def on_message(client, userdata, msg):
    global current_command
    try:
        payload = msg.payload.decode()
        current_command = payload
        print(f"Sinyal Masuk: {payload}")
    except: pass

client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION1, "Mobil_Virtual_Unit")
client.on_message = on_message
client.connect(BROKER, 1883, 60)
client.subscribe(TOPIC)
client.loop_start()

pygame.init()
screen = pygame.display.set_mode((400, 400))
pygame.display.set_caption("Mobil AutoMind (Receiver)")
clock = pygame.time.Clock()

x, y = 200, 200
speed = 4

while True:
    screen.fill((30, 30, 30))
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT: pygame.quit(); sys.exit()

    # Logika Gerak
    if current_command == "MAJU": y -= speed
    elif current_command == "MUNDUR": y += speed
    elif current_command == "KIRI": x -= speed
    elif current_command == "KANAN": x += speed

    # Batas Tembok
    x = max(0, min(360, x))
    y = max(0, min(340, y))

    # Gambar Mobil
    pygame.draw.rect(screen, (220, 50, 50), (x, y, 40, 60)) # Body
    pygame.draw.rect(screen, (255, 255, 0), (x+5, y, 10, 5)) # Lampu Kiri
    pygame.draw.rect(screen, (255, 255, 0), (x+25, y, 10, 5)) # Lampu Kanan

    # Status
    font = pygame.font.SysFont("Arial", 30)
    text = font.render(f"STATUS: {current_command}", True, (255, 255, 255))
    screen.blit(text, (10, 10))

    pygame.display.flip()
    clock.tick(60)