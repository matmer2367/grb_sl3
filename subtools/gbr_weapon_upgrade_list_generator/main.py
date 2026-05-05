import pygame
import functions
import inputManager
from data import weapon_attachement_types, weapon_attachements, weapon_types, weapon_upgrade_types, weapons
import localdata

pygame.init()
pygame.mixer.init()
screen = pygame.display.set_mode((1656, 886), flags=pygame.RESIZABLE, vsync=1)
clock = pygame.time.Clock()
running = True
pygame.font.init()
h1_font = pygame.font.SysFont('Comic Sans MS', 30)
h2_font = pygame.font.SysFont('Comic Sans MS', 20)

functions.load_localdata_from_file()
functions.update_wac_index_register()

STATE_WEAPON_VIEW = 0
STATE_ATTACHEMENTS = 1
STATE_ATTACHEMENTS_LEVEL_INPUT = 2

current_state = STATE_WEAPON_VIEW

weapon_view_page_y = 0
weapon_view_page_y_max = 0

weapon_view_page_screen_margin = 50
weapon_view_page_t_margin = 10
weapon_view_page_t_w = 5
weapon_view_page_t_h = 3

av_screen_margin = 80
av_margin_row = 5
av_h2_height = 50
av_y_margin_lstart = 5
av_list_margin = 5
av_list_t_h = 5
av_setting_box_submargin = 5
    

av_list_y = [0 for i in range(weapon_attachement_types.data.__len__()//weapon_attachement_types.R_LENGTH)]
av_list_max = [functions.get_available_attachements_amount_of_type(i) for i in range(weapon_attachement_types.data.__len__()//weapon_attachement_types.R_LENGTH)]

av_selected_at_type = -1
av_selected_box_list_y = -1

current_selected_weapon_id = -1

def draw_image(screen: pygame.Surface, x, y, width, height):
    pass

def is_mouse_hover(x, y, width, height):
    m_x, m_y = inputManager.reader.get_mouse_pos()
    return m_x > x and m_y > y and m_x < x+width and m_y < y+height

def get_mouse_clicked_box_coord() -> tuple:
    for y in range(weapon_view_page_t_h):
        for x in range(weapon_view_page_t_w):
            block_width = (((screen.get_width()-2*weapon_view_page_screen_margin)/weapon_view_page_t_w)-weapon_view_page_t_margin)
            block_height = (((screen.get_height()-2*weapon_view_page_screen_margin)/weapon_view_page_t_h)-weapon_view_page_t_margin)
            start_x = weapon_view_page_screen_margin+x*block_width+x*weapon_view_page_t_margin
            start_y = weapon_view_page_screen_margin+y*block_height+y*weapon_view_page_t_margin

            if is_mouse_hover(start_x, start_y, block_width, block_height):
                return x, y
    
    return -1, -1

def get_weapon_id_at_box_cord(bx, by) -> int:
    i = (by+weapon_view_page_y)*weapon_view_page_t_w+bx
    if i*weapons.R_LENGTH >= weapons.data.__len__() or i < 0:
        return -1
    return i

def get_weapon_color(weapon_id: int) -> tuple:
    weapon_type_id = weapons.data[weapon_id*weapons.R_LENGTH+weapons.C_WEAPON_TYPE]
    return weapon_types.data[weapon_type_id*weapon_types.R_LENGTH+weapon_types.C_COLOR]

def update_state_weapon_view(screen: pygame.Surface):
    for y in range(weapon_view_page_t_h):
        for x in range(weapon_view_page_t_w):
            block_width = (((screen.get_width()-2*weapon_view_page_screen_margin)/weapon_view_page_t_w)-weapon_view_page_t_margin)
            block_height = (((screen.get_height()-2*weapon_view_page_screen_margin)/weapon_view_page_t_h)-weapon_view_page_t_margin)
            start_x = weapon_view_page_screen_margin+x*block_width+x*weapon_view_page_t_margin
            start_y = weapon_view_page_screen_margin+y*block_height+y*weapon_view_page_t_margin

            
            if is_mouse_hover(start_x, start_y, block_width, block_height):
                pygame.draw.rect(screen, (255,255,255), (start_x, start_y, block_width, block_height), 1)
            else:
                pygame.draw.rect(screen, (155,155,155), (start_x, start_y, block_width, block_height), 1)
            
            i = (y+weapon_view_page_y)*weapon_view_page_t_w+x
            if i*weapons.R_LENGTH+weapons.C_NAME < weapons.data.__len__():
                weapon_name = weapons.data[i*weapons.R_LENGTH+weapons.C_NAME]
                text_surf = h1_font.render(weapon_name, False, get_weapon_color(i))
                screen.blit(text_surf, (start_x+10, start_y+10))


def av_block_selected(att_type: int, list_y: int):
    return att_type == av_selected_at_type and list_y == av_selected_box_list_y

def av_a_block_is_selected() -> bool:
    return av_selected_at_type != -1 and av_selected_at_type != -1

def update_state_attachements_view(screen: pygame.Surface):
    global av_selected_box_list_y, av_selected_at_type
    weapon_name = weapons.data[current_selected_weapon_id*weapons.R_LENGTH+weapons.C_NAME]
    text_surf = h1_font.render(weapon_name, False, (255, 255, 255))
    screen.blit(text_surf, (10, 10))

    t_col = weapon_attachement_types.data.__len__() // weapon_attachement_types.R_LENGTH
    t_row = av_list_t_h
    for x in range(t_col):
        block_width = (((screen.get_width()-2*av_screen_margin)/t_col)-av_margin_row)
        block_height = av_h2_height
        start_x = av_screen_margin+x*block_width+x*av_margin_row
        att_list_start_y = av_screen_margin
        pygame.draw.rect(screen, (255,255,255), (start_x, att_list_start_y, block_width, block_height), 1)
        
        # draw text
        att_type_name = weapon_attachement_types.data[x*weapon_attachement_types.R_LENGTH+weapon_attachement_types.C_NAME]
        text_surf = h1_font.render(att_type_name, False, (255,255,255))
        screen.blit(text_surf, (start_x+10, att_list_start_y+2))

        attachements_list = functions.data_filter(weapon_attachements.data, weapon_attachements.R_LENGTH, weapon_attachements.C_TYPE, x)
        attachements_list = functions.data_select_columns(attachements_list, weapon_attachements.R_LENGTH, weapon_attachements.C_NAME)

        att_list_start_y += av_h2_height+av_y_margin_lstart
        block_height = (screen.get_height()-(2*av_screen_margin+av_h2_height+av_y_margin_lstart+av_list_t_h*av_list_margin))//av_list_t_h
        
        rowbox_x_start = start_x
        rowbox_y_start = att_list_start_y
        rowbox_w = block_width
        rowbox_h = block_height*t_row+av_list_margin*(t_row-1)

        for y in range(t_row):
            start_y = att_list_start_y+y*block_height+y*av_list_margin

            y_scroll = av_list_y[x]
            
            ut_id, ulvl_num, u_order_num = functions.get_wac_row(
                                                weapons.data[current_selected_weapon_id*weapons.R_LENGTH+weapons.C_WEAPON_TYPE],
                                                current_selected_weapon_id,
                                                x,
                                                functions.data_find(weapon_attachements.data, weapon_attachements.R_LENGTH, weapon_attachements.C_TYPE, x)//weapon_attachements.R_LENGTH+y+y_scroll)
            
            if (is_mouse_hover(start_x, start_y, block_width, block_height) and not av_a_block_is_selected()) or av_block_selected(x, y+y_scroll):
                pygame.draw.rect(screen, (255,255,255), (start_x, start_y, block_width, block_height), 1)
                if ut_id != -1:
                    upgrade_type_text = h1_font.render(f"{weapon_upgrade_types.data[ut_id*weapon_upgrade_types.R_LENGTH+weapon_upgrade_types.C_NAME]}", False, weapon_upgrade_types.data[ut_id*weapon_upgrade_types.R_LENGTH+weapon_upgrade_types.C_COLOR])
                    screen.blit(upgrade_type_text, (screen.get_width()-150, 10))
                    pygame.draw.rect(screen, weapon_upgrade_types.data[ut_id*weapon_upgrade_types.R_LENGTH+weapon_upgrade_types.C_COLOR], (start_x-1, start_y-1, block_width+2, block_height+2), 2)
            else:
                pygame.draw.rect(screen, (155,155,155), (start_x, start_y, block_width, block_height), 1)
                if ut_id != -1:
                    pygame.draw.rect(screen, weapon_upgrade_types.data[ut_id*weapon_upgrade_types.R_LENGTH+weapon_upgrade_types.C_COLOR], (start_x-1, start_y-1, block_width+2, block_height+2), 2)

            if is_mouse_hover(start_x, start_y, block_width, block_height) and inputManager.reader.is_wheel_moved() and av_block_selected(x, y+y_scroll):
                if inputManager.reader.is_wheel_moved():
                    next_ut_id = ut_id - inputManager.reader.get_mouse_wheel_y()
                    if next_ut_id < -1:
                        next_ut_id = (weapon_upgrade_types.data.__len__()//weapon_upgrade_types.R_LENGTH)-1
                    elif next_ut_id >= weapon_upgrade_types.data.__len__()//weapon_upgrade_types.R_LENGTH:
                        next_ut_id = -1
                    functions.set_wac_row(
                        weapons.data[current_selected_weapon_id*weapons.R_LENGTH+weapons.C_WEAPON_TYPE],
                        current_selected_weapon_id,
                        av_selected_at_type,
                        functions.data_find(weapon_attachements.data, weapon_attachements.R_LENGTH, weapon_attachements.C_TYPE, av_selected_at_type)//weapon_attachements.R_LENGTH+av_selected_box_list_y,
                        next_ut_id,
                        ulvl_num,
                        u_order_num)

            # draw text
            if y+y_scroll < attachements_list.__len__():
                att_name = attachements_list[y+y_scroll]
                text_surf = h2_font.render(att_name, False, (255,255,255))
                screen.blit(text_surf, (start_x+10, start_y+10))

            if is_mouse_hover(start_x, start_y, block_width, block_height) and inputManager.reader.is_button_clicked(pygame.BUTTON_LEFT):
                if not av_block_selected(x, y+y_scroll):
                    av_selected_box_list_y = y+y_scroll
                    av_selected_at_type = x
                else:
                    av_selected_box_list_y = -1
                    av_selected_at_type = -1
            
        
        if is_mouse_hover(rowbox_x_start, rowbox_y_start, rowbox_w, rowbox_h):
            if not av_a_block_is_selected():
                #pygame.draw.rect(screen, (255,255,255), (rowbox_x_start, rowbox_y_start, rowbox_w, rowbox_h), 1)
                av_list_y[x] -= inputManager.reader.get_mouse_wheel_y()
                
                if av_list_y[x] < 0:
                    av_list_y[x] = 0
                elif av_list_y[x] > av_list_max[x]-1:
                    av_list_y[x] = av_list_max[x]-1


    ut_id, ulvl_num, u_order_num = functions.get_wac_row(
                                    weapons.data[current_selected_weapon_id*weapons.R_LENGTH+weapons.C_WEAPON_TYPE],
                                    current_selected_weapon_id,
                                    av_selected_at_type,
                                    functions.data_find(weapon_attachements.data, weapon_attachements.R_LENGTH, weapon_attachements.C_TYPE, av_selected_at_type)//weapon_attachements.R_LENGTH+av_selected_box_list_y)

    sb_y_start = screen.get_height()-av_screen_margin+av_setting_box_submargin
    sb_h = av_screen_margin-2*av_setting_box_submargin
    sb_w = screen.get_width()*0.1
    sb_c_margin = 3

    for i in range(4):
        screen_mid = screen.get_width()//2
        sb_x_start = (i-2)*(sb_w+sb_c_margin)+screen_mid
        if i == 0:
            text_surf = h2_font.render("upgrade lvl:", False, (255,255,255))
            screen.blit(text_surf, (sb_x_start, sb_y_start+10))
        elif i == 1:
            if is_mouse_hover(sb_x_start, sb_y_start, sb_w, sb_h) and inputManager.reader.is_wheel_moved() and av_a_block_is_selected():
                next_ulvl_num = ulvl_num + inputManager.reader.get_mouse_wheel_y()
                if next_ulvl_num < -1:
                    next_ulvl_num = 99999
                elif next_ulvl_num >= 99999:
                    next_ulvl_num = -1
                functions.set_wac_row(
                    weapons.data[current_selected_weapon_id*weapons.R_LENGTH+weapons.C_WEAPON_TYPE],
                    current_selected_weapon_id,
                    av_selected_at_type,
                    functions.data_find(weapon_attachements.data, weapon_attachements.R_LENGTH, weapon_attachements.C_TYPE, av_selected_at_type)//weapon_attachements.R_LENGTH+av_selected_box_list_y,
                    ut_id,
                    next_ulvl_num,
                    u_order_num)
            if ulvl_num != -1:
                text_surf = h2_font.render(f"{ulvl_num}", False, (255,255,255))
                screen.blit(text_surf, (sb_x_start+10, sb_y_start+10))
            pygame.draw.rect(screen, (255,255,255), (sb_x_start, sb_y_start, sb_w, sb_h), 1)
        elif i == 2:
            text_surf = h2_font.render("order num:", False, (255,255,255))
            screen.blit(text_surf, (sb_x_start+50, sb_y_start+10))
        elif i == 3:
            if is_mouse_hover(sb_x_start, sb_y_start, sb_w, sb_h) and inputManager.reader.is_wheel_moved() and av_a_block_is_selected():
                next_u_order_num = u_order_num + inputManager.reader.get_mouse_wheel_y()
                if next_u_order_num < -1:
                    next_u_order_num = 99999
                elif next_u_order_num >= 99999:
                    next_u_order_num = -1
                functions.set_wac_row(
                    weapons.data[current_selected_weapon_id*weapons.R_LENGTH+weapons.C_WEAPON_TYPE],
                    current_selected_weapon_id,
                    av_selected_at_type,
                    functions.data_find(weapon_attachements.data, weapon_attachements.R_LENGTH, weapon_attachements.C_TYPE, av_selected_at_type)//weapon_attachements.R_LENGTH+av_selected_box_list_y,
                    ut_id,
                    ulvl_num,
                    next_u_order_num)
                
            if u_order_num != -1:
                text_surf = h2_font.render(f"{u_order_num}", False, (255,255,255))
                screen.blit(text_surf, (sb_x_start+10, sb_y_start+10))
            pygame.draw.rect(screen, (255,255,255), (sb_x_start, sb_y_start, sb_w, sb_h), 1)

def update_state_attachements_level_input(screen: pygame.Surface):
    pass

weapons_amount = weapons.data.__len__() // weapons.R_LENGTH
weapon_view_page_y_max = weapons_amount//weapon_view_page_t_w
if weapons_amount%weapon_view_page_t_w > 0:
    weapon_view_page_y_max += 1

while running:
    inputManager.reciever.flush_clicked_buttons()
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.MOUSEBUTTONDOWN:
            inputManager.reciever.onMouseDown(event.button)
        if event.type == pygame.MOUSEBUTTONUP:
            inputManager.reciever.onMouseUp(event.button)
        if event.type == pygame.MOUSEWHEEL:
            inputManager.reciever.onMouseWheel(event.y)
        if event.type == pygame.KEYDOWN:
            inputManager.reciever.onKeyDown(event.key)
        if event.type == pygame.KEYUP:
            inputManager.reciever.onKeyUp(event.key)

    screen.fill("black")

    if current_state == STATE_WEAPON_VIEW:
        if inputManager.reader.is_button_clicked(pygame.BUTTON_LEFT):
            x, y = get_mouse_clicked_box_coord()
            if x != -1 and y != -1:
                id = get_weapon_id_at_box_cord(x, y)
                if id != -1:
                    current_state = STATE_ATTACHEMENTS
                    current_selected_weapon_id = id
        weapon_view_page_y -= inputManager.reader.get_mouse_wheel_y()
        if weapon_view_page_y < 0:
            weapon_view_page_y = 0
        elif weapon_view_page_y > weapon_view_page_y_max-1:
            weapon_view_page_y = weapon_view_page_y_max-1
        update_state_weapon_view(screen)
    elif current_state == STATE_ATTACHEMENTS:
        if inputManager.reader.is_key_clicked(pygame.K_r) or inputManager.reader.is_button_clicked(pygame.BUTTON_X1):
            current_state = STATE_WEAPON_VIEW
        update_state_attachements_view(screen)
    elif current_state == STATE_ATTACHEMENTS_LEVEL_INPUT:
        update_state_attachements_level_input(screen)

    pygame.display.flip()

    clock.tick(60)

pygame.quit()

functions.save_localdata_to_file()
localdata.wac_index_register.clear()
localdata.weapon_attachements_config.clear()
functions.load_localdata_from_file()
functions.generate_txt_data_list()