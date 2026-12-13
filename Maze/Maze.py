import pygame as pg
import random as rm
import copy as cp

moves={
    (1,2):[1,1],
    (1,4):[1,1,1,1],
    (1,6):[1,1,1,1,1,1],
    (2,2):[2,2],
    (2,3):[2,2,2],
    (2,4):[2,2,2,2],
    (2,5):[2,2,2,2,2],
    (2,6):[2,2,2,2,2,2],
    (2,7):[2,2,2,2,2,2,2],
    (2,8):[2,2,2,2,2,2,2,2],
    (2,9):[2,2,2,2,2,2,2,2,2],
    (2,10):[2,2,2,2,2,2,2,2,2,2],
    (3,2):[3,3],
    (3,3):[3,3,3],
    (3,4):[3,3,3,3],
    (3,5):[3,3,3,3,3],
    (3,6):[3,3,3,3,3,3],
    (3,7):[3,3,3,3,3,3,3],
    (3,8):[3,3,3,3,3,3,3,3],
    (3,9):[3,3,3,3,3,3,3,3,3],
    (3,10):[3,3,3,3,3,3,3,3,3,3],
    (4,2):[4,4],
    (4,4):[4,4,4,4],
    (4,6):[4,4,4,4,4,4],
    (4,8):[4,4,4,4,4,4,4,4]
}

dynamic_moves=cp.deepcopy(moves)
total_runs=0
move=[]
unavailable_moves=[]
runs=0
collision_run=0
collisions=0
layers=[]
positions=[]
collision_message=None
maze={}
bottom_maze_not_empty=0

for i in range(21):
    maze_layer={}
    if i%2==0:
        for j in range(0,25):
            maze_layer[j]='█'
    else:
        for j in range(0,25):
            if j==0 or j==24:
                maze_layer[j]='█'
            else:
                maze_layer[j]=' '
    maze[i]=maze_layer
empty_maze=cp.deepcopy(maze)

def check_for_1(move):
    one=0
    for i in move:
        if i[0]==1:
            one=one+1
    if one>=2:
        return True

def equilibrium(move):
    one=0
    two=0
    three=0
    four=0
    for i in move:
        for j in i:
            if j==1:
                one+=1
            elif j==2:
                two+=1
            elif j==3:
                three+=1
            elif j==4:
                four+=1
    if (two-three)>10:
        return 3,11,2
    elif (three-two)>10:
        return 12,20,3
    elif (four-one)>10:
        return 21,24,4

def empty(layers,positions,maze):
    corner_1=0
    corner_2=0
    corner_3=0
    corner_4=0
    if 5<layers[-1]<15:
        for i in range(3,0,-1):
            layer=layers[-1]-(2*i)
            if not (positions[-1]<=7):
                position=positions[-1]-7
                while position!=(positions[-1]+1):
                    if maze[layer][position]==' ':
                        corner_1=corner_1+1
                    position=position+1
        for i in range(3,0,-1):
            layer=layers[-1]-(2*i)
            if not (positions[-1]>=17):
                position=positions[-1]+7
                while position!=(positions[-1]-1):
                    if maze[layer][position]==' ':
                        corner_2=corner_2+1
                    position=position-1
        for i in range(3,0,-1):
            layer=layers[-1]+(2*i)
            if not (positions[-1]<=7):
                position=positions[-1]-7
                while position!=(positions[-1]+1):
                    if maze[layer][position]==' ':
                        corner_3=corner_3+1
                    position=position+1
        for i in range(3,0,-1):
            layer=layers[-1]+(2*i)
            if not (positions[-1]>=17):
                position=positions[-1]+7
                while position!=(positions[-1]-1):
                    if maze[layer][position]==' ':
                        corner_4=corner_4+1
                    position=position-1
    return corner_1,corner_2,corner_3,corner_4

def delete(moves,move,n,i):
    l=list(moves.keys())[move:n+1]
    a=l.index(i)
    return l[a:]

while 20 not in layers:
    total_runs=total_runs+1
    if collision_message!='Coll':
        runs=runs+1
    if runs==1:
        first_move=rm.randrange(1,24)
        move.append(dynamic_moves[(4,rm.randrange(2,8,2))])
        for i in range(len(move[-1])):
            layers.append(i)
            positions.append(first_move)
            maze[layers[-1]][positions[-1]]='#'
    else:
        if collision_message=='Coll':
            for i in range(collisions):
                for j in range(len(move[-1])):
                    if layers[-1]%2==0:
                        maze[layers[-1]][positions[-1]]='█'
                    else:
                        if positions[-1]==0 or positions[-1]==24:
                            maze[layers[-1]][positions[-1]]='█'
                        else:
                            maze[layers[-1]][positions[-1]]=' '
                    layers.pop()
                    positions.pop()
                move.pop()
                runs=runs-1
                if runs==2:
                    break
            runs=runs+1
            collision_message=None
        if runs-collision_run==3:
            collisions=0
        if layers[-1]<=5:
            unavailable_moves.extend(delete(dynamic_moves,0,2,(1,layers[-1]-(-1))))
        if layers[-1]>=17:
            if layers[-1]!=19:
                if bottom_maze_not_empty==2:
                    unavailable_moves.extend(delete(dynamic_moves,21,24,(4,21-layers[-1])))
                else:
                    unavailable_moves.extend(delete(dynamic_moves,21,24,(4,2)))
                    bottom_maze_not_empty=bottom_maze_not_empty+1
        if positions[-1]<=10:
            if positions[-1]==1:
                unavailable_moves.extend(delete(dynamic_moves,3,11,(2,2)))
            else:
                unavailable_moves.extend(delete(dynamic_moves,3,11,(2,positions[-1])))
        if positions[-1]>=14:
            if positions[-1]==23:
                unavailable_moves.extend(delete(dynamic_moves,12,20,(3,2)))
            else:
                unavailable_moves.extend(delete(dynamic_moves,12,20,(3,24-positions[-1])))
        if move[-1][0]==1:
            unavailable_moves.extend(delete(dynamic_moves,21,24,(4,2)))
        elif move[-1][0]==2:
            unavailable_moves.extend(delete(dynamic_moves,12,20,(3,2)))
        elif move[-1][0]==3:
            unavailable_moves.extend(delete(dynamic_moves,3,11,(2,2)))
        elif move[-1][0]==4:
            unavailable_moves.extend(delete(dynamic_moves,0,2,(1,2)))
        if move[-1][0]!=4 and (5<layers[-1]) and ((not check_for_1(move)) or empty(layers,positions,maze)[0]>24 or empty(layers,positions,maze)[1]>24):
            unavailable_moves.extend(delete(dynamic_moves,3,11,(2,2)))
            unavailable_moves.extend(delete(dynamic_moves,12,20,(3,2)))
            unavailable_moves.extend(delete(dynamic_moves,21,24,(4,2)))
        if empty(layers,positions,maze)[2]>24 and move[-1][0]!=3:
            unavailable_moves.extend(delete(dynamic_moves,0,2,(1,2)))
            unavailable_moves.extend(delete(dynamic_moves,12,20,(3,2)))
            unavailable_moves.extend(delete(dynamic_moves,21,24,(4,4)))
        elif empty(layers,positions,maze)[3]>24 and move[-1][0]!=2:
            unavailable_moves.extend(delete(dynamic_moves,0,2,(1,2)))
            unavailable_moves.extend(delete(dynamic_moves,3,11,(2,2)))
            unavailable_moves.extend(delete(dynamic_moves,21,24,(4,4)))
        if equilibrium(move):
            unavailable_moves.extend(delete(dynamic_moves,equilibrium(move)[0],equilibrium(move)[1],(equilibrium(move)[2],2)))
        if runs>2 and move[-1][0]==4 and  move[-2][0]==4:
            unavailable_moves.extend(delete(dynamic_moves,21,24,(4,2)))
        unavailable_moves.extend(delete(dynamic_moves,21,24,(4,6)))
        unavailable_moves=set(unavailable_moves)
        for i in unavailable_moves:
            del dynamic_moves[i]
        move.append(list(dynamic_moves.values())[rm.randrange(len(list(dynamic_moves.values())))])
        if move[-1][0]==1:
            for i in range(len(move[-1])):
                layers.append(layers[-1]-1)
                positions.append(positions[-1])
                if maze[layers[-1]][positions[-1]]=='#':
                    layers.pop()
                    positions.pop()
                    for j in range(i):
                        if layers[-1]%2==0:
                            maze[layers[-1]][positions[-1]]='█'
                        else:
                            if positions[-1]==0 or positions[-1]==24:
                                maze[layers[-1]][positions[-1]]='█'
                            else:
                                maze[layers[-1]][positions[-1]]=' '
                        layers.pop()
                        positions.pop()
                    move.pop()
                    collisions=collisions+1
                    runs=runs-1
                    collision_run=runs
                    collision_message='Coll'
                    break
                else:
                    maze[layers[-1]][positions[-1]]='#'
        elif move[-1][0]==2:
            for i in range(len(move[-1])):
                layers.append(layers[-1])
                positions.append(positions[-1]-1)
                if maze[layers[-1]][positions[-1]]=='#':
                    layers.pop()
                    positions.pop()
                    for j in range(i):
                        if layers[-1]%2==0:
                            maze[layers[-1]][positions[-1]]='█'
                        else:
                            if positions[-1]==0 or positions[-1]==24:
                                maze[layers[-1]][positions[-1]]='█'
                            else:
                                maze[layers[-1]][positions[-1]]=' '
                        layers.pop()
                        positions.pop()
                    move.pop()
                    collisions=collisions+1
                    runs=runs-1
                    collision_run=runs
                    collision_message='Coll'
                    break
                else:
                    maze[layers[-1]][positions[-1]]='#'
        elif move[-1][0]==3:
            for i in range(len(move[-1])):
                layers.append(layers[-1])
                positions.append(positions[-1]+1)
                if maze[layers[-1]][positions[-1]]=='#':
                    layers.pop()
                    positions.pop()
                    for j in range(i):
                        if layers[-1]%2==0:
                            maze[layers[-1]][positions[-1]]='█'
                        else:
                            if positions[-1]==0 or positions[-1]==24:
                                maze[layers[-1]][positions[-1]]='█'
                            else:
                                maze[layers[-1]][positions[-1]]=' '
                        layers.pop()
                        positions.pop()
                    move.pop()
                    collisions=collisions+1
                    runs=runs-1
                    collision_run=runs
                    collision_message='Coll'
                    break
                else:
                    maze[layers[-1]][positions[-1]]='#'
        elif move[-1][0]==4:
            if layers[-1]==19:
                layers.append(layers[-1]+1)
                positions.append(positions[-1])
                maze[layers[-1]][positions[-1]]='#'
            else:
                for i in range(len(move[-1])):
                    layers.append(layers[-1]+1)
                    positions.append(positions[-1])
                    if maze[layers[-1]][positions[-1]]=='#':
                        layers.pop()
                        positions.pop()
                        for j in range(i):
                            if layers[-1]%2==0:
                                maze[layers[-1]][positions[-1]]='█'
                            else:
                                if positions[-1]==0 or positions[-1]==24:
                                    maze[layers[-1]][positions[-1]]='█'
                                else:
                                    maze[layers[-1]][positions[-1]]=' '
                            layers.pop()
                            positions.pop()
                        move.pop()
                        collisions=collisions+1
                        runs=runs-1
                        collision_run=runs
                        collision_message='Coll'
                        if layers[-1]>13 and bottom_maze_not_empty!=2:
                            bottom_maze_not_empty=0
                        break
                    else:
                        maze[layers[-1]][positions[-1]]='#'
        dynamic_moves=cp.deepcopy(moves)
        unavailable_moves=[]
    if 20 in layers and runs<15:
        maze=cp.deepcopy(empty_maze)
        layers=[]
        positions=[]
        move=[]
        runs=0
        collision_run=0
        collisions=0
        bottom_maze_not_empty=0
        collision_message=None
    if total_runs==15000:
        maze=cp.deepcopy(empty_maze)
        layers=[]
        positions=[]
        move=[]
        runs=0
        collision_run=0
        collisions=0
        total_runs=0
        bottom_maze_not_empty=0
        collision_message=None

layer=[0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23]
layer_unchanged=cp.deepcopy(layer)
first_wall_hole,second_wall_hole,third_wall_hole=0,0,0
first_wall_hole_available,second_wall_hole_available,third_wall_hole_available=None,None,None
for i in range(1,20):
    if i!=1:
        if first_wall_hole>3 and first_wall_hole<20:
            del layer[first_wall_hole-3:first_wall_hole+4]
        if second_wall_hole>3 and second_wall_hole<20:
            del layer[second_wall_hole-3:second_wall_hole+4]
        for j in range(1,24):
            if maze[i][j]=='#' and j in layer:
                layer.remove(j)
        if len(layer)>1:
            first_wall_hole=rm.choice(layer[1:])
        else:
            first_wall_hole_available='NO' 
        if first_wall_hole<=8:
            del layer[:9]
        elif 8<first_wall_hole<17:
            del layer[9:17]
        elif first_wall_hole>=17:
            del layer[17:]
        if len(layer)>1:
            second_wall_hole=rm.choice(layer[1:])
        else:
            second_wall_hole_available='NO' 
        if second_wall_hole<=8:
            del layer[:9]
        elif 8<second_wall_hole<17:
            del layer[9:17]
        elif second_wall_hole>=17:
            del layer[17:]
        if len(layer)>1:
            third_wall_hole=rm.choice(layer[1:])
        else:
            third_wall_hole_available='NO' 
    else:
        for j in range(1,24):
            if maze[i][j]=='#':
                layer.remove(j)
        if len(layer)>0:
            first_wall_hole=rm.choice(layer[1:])
        else:
            first_wall_hole_available='NO' 
        if first_wall_hole<=8:
            del layer[:9]
        elif 8<first_wall_hole<17:
            del layer[9:17]
        elif first_wall_hole>=17:
            del layer[17:]
        if len(layer)>1:
            second_wall_hole=rm.choice(layer[1:])
        else:
            second_wall_hole_available='NO' 
        if second_wall_hole<=8:
            del layer[:9]
        elif 8<second_wall_hole<17:
            del layer[9:17]
        elif second_wall_hole>=17:
            del layer[17:]
        if len(layer)>1:
            third_wall_hole=rm.choice(layer[1:])
        else:
            third_wall_hole_available='NO' 
    if i%2==0:
        if not first_wall_hole_available:
            maze[i][first_wall_hole]=' '
        if not second_wall_hole_available:
            maze[i][second_wall_hole]=' '
        if not third_wall_hole_available:
            maze[i][third_wall_hole]=' '
    else:
        if not first_wall_hole_available:
            maze[i][first_wall_hole]='█'
        if not second_wall_hole_available:
            maze[i][second_wall_hole]='█'
        else:
            if first_wall_hole in layer:
                layer.remove(first_wall_hole)
            if len(layer)>1:
                second_wall_hole=rm.choice(layer[1:])
                maze[i][second_wall_hole]='█'
        if not third_wall_hole_available:
            maze[i][third_wall_hole]='█'
        else:
            if first_wall_hole in layer:
                layer.remove(first_wall_hole)
            if second_wall_hole in layer:
                layer.remove(second_wall_hole)
            if len(layer)>1:
                third_wall_hole=rm.choice(layer[1:])
                maze[i][third_wall_hole]='█'
    layer=cp.deepcopy(layer_unchanged)

for i in maze:
    for j in maze[i]:
        if maze[i][j]=='#':
            maze[i][j]=' '

pg.init()

w,h=1365,697 #1365,697 - 600,588 = 765,109 = 382+383,54+55
screen=pg.display.set_mode((w,h))

player_img=pg.image.load("D:\\Rakshan\\Python-Projects\\Maze\\Player\\Player.png").convert_alpha()
player_img=pg.transform.scale(player_img, (20,20))
player=pg.sprite.Sprite()
player.image=player_img
player.rect=player_img.get_rect(topleft=(683, 0))
player.mask=pg.mask.from_surface(player.image)
background=pg.image.load("D:\\Rakshan\\Python-Projects\\Maze\\Background and Foreground\\Background.png").convert_alpha()
background_rect=background.get_rect(topleft=(0,0))
transparent_img=pg.image.load("D:\\Rakshan\\Python-Projects\\Maze\\Background and Foreground\\Block.png").convert_alpha()
transparent_img_rect=transparent_img.get_rect(center=(683,55))

class block(pg.sprite.Sprite):
    def __init__(self,value:str,sides:str,image:pg.Surface,rect:pg.Rect):
        super().__init__()
        self.value=value
        self.sides=sides
        self.image=image
        self.rect=rect
        self.mask=pg.mask.from_surface(self.image)

block_sprites=pg.sprite.Group()

def remove(actual_location,location):
    for i in actual_location:
        location.remove(i)

x,y=383,55
for i in maze.keys():
    for j in maze[i].keys():
        actual_location=[]
        location=['T','L','R','B']
        if maze[i][j]=='█':
            maze[i][j]=block(maze[i][j],'',pg.image.load("D:\\Rakshan\\Python-Projects\\Maze\\Blocks and Plants\\.png").convert_alpha(),(0,0))
            if i==0:
                actual_location.append('T')
            elif i==20:
                actual_location.append('B')
            if j==0:
                actual_location.append('L')
            elif j==24:
                actual_location.append('R')
            remove(actual_location,location)
            for k in location:
                if k=='T' and (maze[i-1][j]=='█' or type(maze[i-1][j])==block):
                    maze[i][j].sides+='T'
                elif k=='L' and (maze[i][j-1]=='█' or type(maze[i][j-1])==block):
                    maze[i][j].sides+='L'
                elif k=='R' and (maze[i][j+1]=='█' or type(maze[i][j+1])==block):
                    maze[i][j].sides+='R'
                elif k=='B' and (maze[i+1][j]=='█' or type(maze[i+1][j])==block):
                    maze[i][j].sides+='B'
            maze[i][j].image=pg.image.load("D:\\Rakshan\\Python-Projects\\Maze\\Blocks and Plants\\"+maze[i][j].sides+".png").convert_alpha()
            maze[i][j].rect=maze[i][j].image.get_rect(topleft=(x, y))
            block_sprites.add(maze[i][j]) 
        x=x+24
    y=y+28
    x=383

tp_from_0x=False
tp_from_lastx=False
tp_from_0y=False
tp_from_lasty=False

def move(keys,speed,sprite,block_sprites):
    potential_sprite=cp.copy(sprite)
    potential_sprite.image=sprite.image.copy()
    potential_sprite.rect=sprite.rect.copy()
    potential_sprite.mask=sprite.mask.copy()
    colliding=False
    if keys[pg.K_LEFT]:
        for i in range(speed):
            potential_sprite.rect.x-=1
            if pg.sprite.spritecollide(potential_sprite, block_sprites, False):
                if pg.sprite.spritecollide(potential_sprite,block_sprites,False,pg.sprite.collide_mask):
                    potential_sprite.rect.x+=1
                    colliding=True
                    break
    if keys[pg.K_RIGHT]:
        for i in range(speed):
            potential_sprite.rect.x+=1
            if pg.sprite.spritecollide(potential_sprite, block_sprites, False):
                if pg.sprite.spritecollide(potential_sprite,block_sprites,False,pg.sprite.collide_mask):
                    potential_sprite.rect.x-=1
                    colliding=True
                    break
    if keys[pg.K_UP]:
        for i in range(speed):
            potential_sprite.rect.y-=1
            if pg.sprite.spritecollide(potential_sprite, block_sprites, False):
                if pg.sprite.spritecollide(potential_sprite,block_sprites,False,pg.sprite.collide_mask):
                    potential_sprite.rect.y+=1
                    colliding=True
                    break
    if keys[pg.K_DOWN]:
        for i in range(speed):
            potential_sprite.rect.y+=1
            if pg.sprite.spritecollide(potential_sprite, block_sprites, False):
                if pg.sprite.spritecollide(potential_sprite,block_sprites,False,pg.sprite.collide_mask):
                    potential_sprite.rect.y-=1
                    colliding=True
                    break
    sprite.rect=potential_sprite.rect
    return colliding

def teleport(sprite,tp_from_0x,tp_from_lastx,tp_from_0y,tp_from_lasty,w,h):
    if sprite.rect.right<=0 and tp_from_lastx==False:
        sprite.rect.left=w
        tp_from_0x=True
    if sprite.rect.left>=w and tp_from_0x==False:
        sprite.rect.right=0
        tp_from_lastx=True
    if sprite.rect.right!=0:
        tp_from_lastx=False
    if sprite.rect.left!=w:
        tp_from_0x=False

    if sprite.rect.bottom<=0 and tp_from_lasty==False:
        sprite.rect.top=h
        tp_from_0y=True
    if sprite.rect.top>=h and tp_from_0y==False:
        sprite.rect.bottom=0
        tp_from_lasty=True
    if sprite.rect.bottom!=0:
        tp_from_lasty=False
    if sprite.rect.top!=h:
        tp_from_0y=False

transparent_speed=10
transparent=0
collision_happens=False

FPS=60
clock=pg.time.Clock()
speed=5
run = True
while run:
    clock.tick(FPS)

    for event in pg.event.get():
        if event.type==pg.QUIT:
            run = False

    keys=pg.key.get_pressed()
    if keys[pg.K_LEFT]:
        player_img=pg.image.load("D:\\Rakshan\\Python-Projects\\Maze\\Player\\Player_Left.png").convert_alpha()
        player_img=pg.transform.scale(player_img, (20,20))
        player.image=player_img
    elif keys[pg.K_RIGHT]:
        player_img=pg.image.load("D:\\Rakshan\\Python-Projects\\Maze\\Player\\Player_Right.png").convert_alpha()
        player_img=pg.transform.scale(player_img, (20,20))
        player.image=player_img
    else:
        player_img=pg.image.load("D:\\Rakshan\\Python-Projects\\Maze\\Player\\Player.png").convert_alpha()
        player_img=pg.transform.scale(player_img, (20,20))
        player.image=player_img

    colliding=move(keys,speed,player,block_sprites)
    teleport(player,tp_from_0x,tp_from_lastx,tp_from_0y,tp_from_lasty,w,h)

    screen.blit(transparent_img,transparent_img_rect)
    screen.blit(background,background_rect)
    block_sprites.draw(screen)
    screen.blit(player.image,player.rect)

    if colliding:
        collision_happens=True
        transparent=256
    if transparent>0:
        transparent_img.set_alpha(transparent)
        screen.blit(transparent_img, transparent_img_rect)
    if collision_happens:
        transparent-=transparent_speed
        if transparent<=0:
            transparent=0
            collision_happens=False
    
    pg.display.update()
pg.quit()