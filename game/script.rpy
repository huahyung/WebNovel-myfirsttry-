# Вы можете расположить сценарий своей игры в этом файле.

# Определение персонажей игры.
define reg = Character("Рон Легион-Смерти", color="#0099BB")
define merv = Character("Мервин Попплуэлл", color="#007799")
define roy = Character("Ройстон Медовая-Бабочка", color="#0044CC")
define rai = Character("Рейн", color="#8888EE")
define cla = Character("Клэр", color="#AA1100")
define gr = Character("???", color="#AA1100")
define man = Character("Человек в комбинезоне", color="#EE1100")
define slideleft = CropMove(2.0, "slideleft")
define fireflash = Fade(0.1, 0.0, 0.5, color="#e40")
image office1= "office1.jpg"
image office2= "office2.jpg"
image fire1 = "fire1.png"
image fire2 = "fire2.png"
image fire3 = "fire3.png"
image fire4 = "fire4.png"
# Игра начинается здесь:
label start:

    $ sips = 0
    $ time = 0
    $ items = []
    $ dvd_found = False
   
    scene office1
    with slideleft
    show рон:
        xalign 0.0
        xpos 0.2
        ypos 0.2
    with dissolve
    play music "audio/office.mp3" 
    "Рон Легион-Смерти, правительственный эксперт по кибербезопасности, бездельничал за своим рабочим столом."

    "Вместо работы над проектом, он смотрел смешные видеоролики в интернете."

    "Рон находился в депрессии из-за смерти своего лучшего и единственного друга по офису Мервина Попплуэлла."
    
    menu deskaction:
     "Выбери действие"
     "Посетить зону с питьевым фонтанчиком":
         $ time += 1
         hide office1
         show fontain
         jump drinkingfountain
        
         
     "Осмотреть рабочий стол коллеги":
         $ time += 1
         hide office1
         show office2
         jump neighboringdesk
         

    menu drinkingfountain:
             "Выбери действие"
  

             "Вернуться к своему рабочему столу":
                 hide fontain
                 show office1
                 jump deskaction
                 

             "Выпить":
                 $ sips += 1
                

                 if sips<3:
                     "Сделано глотков [sips]."
                     show office1
                     with dissolve
                     jump deskaction
                 elif sips==3:
                     "После [sips] глотков, вы утолили жажду."
                     show office1
                     with dissolve
                     jump deskaction
                 else:
                     "Пропало желание пить."
                     show office1
                     with dissolve
                     jump deskaction
    label neighboringdesk:
                if time>3:
                    jump emailreceived

                if time<=2:
                    "Коллега ушел рано. Его рабочий стол пуст."
                    hide office2
                    show office1
                    with dissolve
                    show рон
                    jump deskaction
                else:
                    "Соседний рабочий стол убран."
                    hide office2
                    show office1
                    with dissolve
                    show рон
                    jump deskaction

    label emailreceived:
        scene office1
        with dissolve
        
        "Рон вернулся к своему рабочему столу, и замечает, что ему пришло письмо."
        play sound "audio/уведомление.mp3" loop
        scene email
        with dissolve
        stop sound
        
        "Оно содержало следующее сообщение: \"Встретимся сегодня в семь вечера в Парке возле Aрки. Никому не говори об этой встречи …\""
        "... и подписано Мервин Попплуэлл."
        reg "Это какая-то шутка. Мервина же больше нет."
        "Рон решает позвонить Ройстону сотруднику из технической поддержки, чтобы узнать, кто прислал это письмо."
        "После телефонного звонка, выясняется, что письмо настоящее, и Ройстон просит Рона подняться на верхний этаж."
    label topfloor:

        scene top floor
        with dissolve
        "Рон поднимется на второй этаж"

        scene top floor2
        # Показываем изображение телефона
        show phone:
            xalign 0.0
            xpos 0.4
            ypos 0.18
        with easeinleft

        "Там Рон находит мобильный телефон 80-х годов, и забирает его с собой."

        hide phone
        with easeoutright
        $ items.append("специальный телефон")
        stop music
        scene london
        with dissolve
        play music "audio/улица1.mp3" 
    # Если игрок выпил слишком много воды, показываем сообщение
        if sips >= 3: 
            "Нужно сходить в туалет."
        "Он всё же решается на встречу, предложенную в электронном письме."
        stop music
        # Парк
        label hydepark:
            scene park
            with dissolve
            play music "audio/парк.mp3" 
            "Парк находился всего в нескольких минутах ходьбы от офиса. Идя по дороге к арке парка"
            $ items.append("монета")  

            # Сортируем список элементов
            $ items.sort()

    
            "Рон замечаете монету в земле. Он поднял ее и положил в карман."
            scene park2
            with dissolve

            "Возле Арки парка никого не было."
            "Рон довольно долго ждал, но никто так и не пришел."
            "Разочаровавшись, он отправился домой."
            stop music
    # Офис Инферно
    label inferno:
        scene fire
        play music "audio/пожар.mp3" fadein 0.5
        "На обратной дороге Рон замечает, что горит его офис."
        show рон грустни: 
            xalign 0.0
            xpos 0
            ypos 0.2
        with dissolve
        reg "Если бы я задержался немного на работе перед тем, как пойти в парк, то может быть предотвратил пожар."
        play sound "audio/телефонн.mp3" loop

        "В этот момент из портфеля послышался звук звонящего телефон. Взволнованный Рон с трудом достаёт его и отвечает на звонок."
        hide рон грустни
        stop sound
        show roy:
            xalign 0.0
            xpos 0.25
            ypos 0.2
        with dissolve

        roy "Спаси розовый DVD-диск. У тебя осталось около десяти минут, прежде чем его поглотит огонь."

        hide roy
        play music "audio/пожарная тревога.mp3" fadein 5.0 fadeout 5.0

        "Речь шла про систему безопасности «Август», которую должны интегрировать во все государственные службы страны. "
        jump actionscene
    label show_fire:
            $ num = renpy.random.randint(1, 4)
            $ which = "fire" + str(num)
            show expression which
            with fireflash
            return

    label check_dvd:
            # воспроизвести звук если dvd_found не равно True
           if dvd_found == False:
                $ items.append("DVD-диск")
                $ items.sort()
                $ dvd_found = True
                return

    label actionscene:
    scene alley
    with dissolve
    
    "Оказавшись возле офиса, Рон, недолго думая, взбирается по пожарной лестнице."
    
    
    $ time = 25
    $ dvd_found = False
    
    image sparks = Fixed(
        SnowBlossom(im.FactorScale("images/fireparticle.png",1.0),count=12,start=5),
        SnowBlossom(im.FactorScale(im.Alpha("images/fireparticle.png",0.8),0.6),count=15,yspeed=(50,125)))
    show sparks

    jump officefire

label officefire:
    scene officefire
    show sparks
    if time < 5:
        jump burn
    
    menu:
        "Выбери действие. У вас осталось [time] секунд. Вы находитесь в помещении офиса."
        "Подбежать к своему рабочему столу":
            call checktime from _call_checktime
            jump firedesk_a

        "Подбежать к столу коллеги":
            call checktime from _call_checktime_1
            jump firedesk_b

        "Подбежать к столу другого коллеги":
            call checktime from _call_checktime_2
            call check_dvd from _call_check_dvd
            jump firedesk_c

label outwindow:
    if time < 5:
        jump burn
        
    menu:
        "Выбери действие. У вас осталось [time] секунд. Вы находитесь в помещении офиса."
        "Вылезти через окно":
            call checktime from _call_checktime_3
            jump window

        "Подбежать к своему рабочему столу":
            call checktime from _call_checktime_4
            jump firedesk_a

        "Подбежать к столу коллеги":
            call checktime from _call_checktime_5
            jump firedesk_b

        "Подбежать к столу другого коллеги":
            call checktime from _call_checktime_6
            call check_dvd from _call_check_dvd_1
            jump firedesk_c

label firedesk_a:
    scene office1infire
    show sparks
    if time < 5:
        jump burn
        
    menu:
        "Выбери действие. У вас осталось [time] секунд. Вы находитесь возле своего рабочего стола, но здесь нет DVD-диска, только пламя."
        "Вернуться в помещение офиса":
            call checktime from _call_checktime_7
            if dvd_found == False:
                jump officefire
            else:
                jump outwindow

        "Подбежать к столу коллеги":
            call checktime from _call_checktime_8
            jump firedesk_b

        "Подбежать к столу другого коллеги":
            call checktime from _call_checktime_9
            call check_dvd from _call_check_dvd_2
            jump firedesk_c

label firedesk_b:
    scene office2infire
    show sparks
    if time < 5:
        jump burn
        
    menu:
        "Выбери действие. У вас осталось [time] секунд. Вы находитесь возле стола своего коллеги, но здесь нет DVD-диска, только дым."
        "Вернуться в помещение офиса":
            call checktime from _call_checktime_10
            if dvd_found == False:
                jump officefire
            else:
                jump outwindow

        "Вернуться к своему рабочему столу":
            call checktime from _call_checktime_11
            jump firedesk_a

        "Подбежать к столу другого коллеги":
            call checktime from _call_checktime_12
            call check_dvd from _call_check_dvd_3
            jump firedesk_c

label firedesk_c:
    scene office3infire
    show sparks
    if time < 5:
        jump burn
        
    menu:
        "Вы нали диск! Выбери действие. У вас осталось [time] секунд. Вы находитесь возле стола другого коллеги."
        "Вернуться в помещение офиса":
            call checktime from _call_checktime_13
            if dvd_found == False:
                jump officefire
            else:
                jump outwindow

        "Подбежать к своему рабочему столу":
            call checktime from _call_checktime_14
            jump firedesk_a

        "Подбежать к столу коллеги":
            call checktime from _call_checktime_15
            jump firedesk_b

label window:
    scene переулокjpg
    stop music
    "В конце концов вы находите спасение, выбравшись из офиса через окно и спустившись по пожарной лестнице!"
    
    $ randomdialogue = renpy.random.choice(['Телефон в портфеле снова зазвонил.', 'Из портфеля раздался пронзительно громкий звук.', 'Зазвонил старый мобильный телефон.'])
    play sound "audio/телефонн.mp3" loop
    "[randomdialogue]"
    
    stop sound
    show roy:
        xalign 0.0
        xpos 0.2
        ypos 0.2
    with dissolve

    roy "Молодец. Теперь иди домой и жди дальнейших указаний. Если необходимо, защити диск ценой своей жизни."
    
    jump home

label burn:
    "Задыхаясь от дыма, вы теряете сознание и сгораете заживо."
    if dvd_found == True:
        "В результате после пожара спасатели обнаружили труп с DVD-диском в руках."
    stop music
    # Возвращаемся в главное меню
    $ renpy.full_restart()

label checktime:
    # вызываем функцию show_fire
    call show_fire from _call_show_fire
    #play sound "sounds/woosh.wav"
    $ time -= 5
    return
label home:
    scene london2
    play music "audio/улица2.mp3"
    with dissolve

    # Мы используем музыкальный канал для воспроизведения фона, так как он
    # позволяет зациклит и применить затухание к аудио дорожке.
    #play music [ "sounds/london_bridge.wav" ] fadein 10.0 loop

    "Чем ближе Рон становился к дому, тем спокойней себя чувствовал." 

    play sound "audio/телефонн.mp3" loop

    "Телефон снова зазвонил."
    stop sound

    "Ответив, он услышал женский голос."
   
    # Показываем Рейн с серьёзным лицом
    show rai :
        xalign 0.0
        xpos 0.2
        ypos 0.1
    with dissolve
    rai "{i}Ни в коем случае, не возвращайтесь домой!{/i} Покинь город прямо {u}сейчас.{/u} Сядь на поезд, и уезжай на север."
    rai "Главное не задерживайся! Чуть позже я тебе перезвоню. {b}И не потеряй диск!{/b}"
    hide rai
    $ renpy.movie_cutscene("videos/londonv.mp4")
    scene door
    with dissolve
    "Оказавшись возле своей квартиры, Рон услышал странные звуки. Чтобы понять что там происходит, он приложил ухо к двери, {cps=5}но звук стал только громче.{/cps}"
    "{k=-1.5}Что-то не так.{/k} {k=1.5}Рон вспомнил совет девушки и ушел прочь.{/k}"
    "Он направился на вокзал. По дороге случайно оглянулся назад, и{vspace=25}{w}заметил, что за ним следует человек."
    scene street
    show челик в комбезеjpg:
        xalign 0.0
        xpos 0.2
        ypos 0.1
    with dissolve
    "С неестественно большими глазами, одетый в голубой комбинезон. Он выглядел как-то не естественно, хоть и имел фигуру человека. {fast} От него тянуло страхом, что аж замирало сердце."
    hide челик в комбезеjpg
    scene station
    with dissolve
    stop music fadeout 5.0

    "Рон побежал. Остановился только возле вокзала, задыхаясь и кашляя. Он надеялся, что оторвался от преследователя."
    "Следуя совету Рейн, Рон направился взять билет на ближайший поезд, который идет на север."
    show клэр:
        xalign 0.0
        xpos 0.2
        ypos 0.1
    with dissolve
    gr "Извините!"  
    "Кто-то обратился к Рону. Темноволосая девушка возникла из не откуда, заблокировав проход в вагон." 
    gr "Это поезд на север?" 
    "Девушка вызывала, только сомнение." 
    reg "Да, поезд идёт на север"  
    "Рон пройдя мимо неё заскочил в вагон."
    scene vagon
    with dissolve
    "Найдя своё место, Рон сел, и поезд трогается с места."
    "Девушка снова встретилась с Роном, так как оказалось их места находятся рядом."
    "Она представилась, что её зовут Клер, и извинилась, что снова создаёт ему неудобства."
    "Клэр села, надела наушники, и закрыла глаза."
    "Это обрадовало Рона, теперь он может спокойно собраться с мыслями и подумать"
    show клэр:
        xalign 0.0
        xpos 0.2
        ypos 0.1
    with dissolve
    "Клер вытащила наушники, и достала флягу. Заметив, что Рон смотрит на неё, предложила сделать глоток."
    cla "Хотите выпить?"
    menu drink:
     "Да, спасибо":
         jump drinkk
         
     "Спасибо, но откажусь":
         jump nodrinl

    label nodrinl:
        cla "Как хотите"
        hide клэр
        jump vagon
    label drinkk:
        cla "Держи.."
        "Клэр протянула ему флягу с ромом"
        $ drank = 0
        $ drank += 1
        "Уровень опьянения: [drank]"
        "Рон опьянел и уснул, Клэр забрала диск"
        hide клэр
        jump finish1

    label vagon:
        scene vagon2
        show челик в комбезеjpg:
            xalign 0.0
            xpos 0.5
            ypos 0.1
        with dissolve
        "Между рядами сонных пассажиров появился человек в синем комбинезоне."
        "Он всё так же выглядел не естественно и пугающе."
        "Человек, что-то кинул в Рона, тот инстинктивно вскочили и побежал по проходу вагона."
        "Клэр кивнула, дав сигнал странному человеку последовать за Роном."
        scene vg2 

        "Идя быстрым шагом, Рон пытался найти укрытие."
        "Но человек в комбинезоне с лысой головой преследовал его не давая это сделать."
        scene toilet
        show рон грустни:
            xalign 0.0
            xpos 0.3
            ypos 0.1
        with dissolve
        "Он спрятался в туалете"
        "В след последовали сильные удары в дверь. Это тупик."
        "Дверь выломали"
        scene tl2
        show челик в комбезеjpg:
            xalign 0.0
            xpos 0.4
            ypos 0.1
        with dissolve
        show клэр:
            xalign 0.0
            xpos 0.2
            ypos 0.1
        with dissolve
        "Они вырубили Рона и забрали диск"
        jump finish1
label finish1:
        scene end
        "На следущий день пришельцы использовали диск и захватили мир"
        scene end2
init python:
        items = []
        def display_items_overlay():
            if len(items)>0:
                inventory = "Инвентарь: "
                for i in range(0, len(items)):
                    item_name = items[i].title()
                    if i > 0:
                        inventory += ", "
                    inventory += item_name
                ui.frame()
                ui.text(inventory)
        config.overlay_functions.append(display_items_overlay)

return
  