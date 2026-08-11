def link_id(ids, ep_act = 'V25A2'):
    episode =  {'E1A1':'3f61c772-4560-cd3f-5d3f-a7ab5abda6b3',
                'E1A2':'0530b9c4-4980-f2ee-df5d-09864cd00542',
                'E1A3':'46ea6166-4573-1128-9cea-60a15640059b',
                'E2A1':'97b6e739-44cc-ffa7-49ad-398ba502ceb0',
                'E2A2':'ab57ef51-4e59-da91-cc8d-51a5a2b9b8ff',
                'E2A3':'52e9749a-429b-7060-99fe-4595426a0cf7',
                'E3A1':'2a27e5d2-4d30-c9e2-b15a-93b8909a442c',
                'E3A2':'4cb622e1-4244-6da3-7276-8daaf1c01be2',
                'E3A3':'a16955a5-4ad0-f761-5e9e-389df1c892fb',
                'E4A1':'573f53ac-41a5-3a7d-d9ce-d6a6298e5704',
                'E4A2':'d929bc38-4ab6-7da4-94f0-ee84f8ac141e',
                'E4A3':'3e47230a-463c-a301-eb7d-67bb60357d4f',
                'E5A1':'67e373c7-48f7-b422-641b-079ace30b427',
                'E5A2':'7a85de9a-4032-61a9-61d8-f4aa2b4a84b6',
                'E5A3':'aca29595-40e4-01f5-3f35-b1b3d304c96e',
                'E6A1':'9c91a445-4f78-1baa-a3ea-8f8aadf4914d',
                'E6A2':'34093c29-4306-43de-452f-3f944bde22be',
                'E6A3':'2de5423b-4aad-02ad-8d9b-c0a931958861',
                'E7A1':'0981a882-4e7d-371a-70c4-c3b4f46c504a',
                'E7A2':'03dfd004-45d4-ebfd-ab0a-948ce780dac4',
                'E7A3':'4401f9fd-4170-2e4c-4bc3-f3b4d7d150d1',
                'E8A1':'ec876e6c-43e8-fa63-ffc1-2e8d4db25525',
                'E8A2':'22d10d66-4d2a-a340-6c54-408c7bd53807',
                'E8A3':'4539cac3-47ae-90e5-3d01-b3812ca3274e',
                'E9A1':'52ca6698-41c1-e7de-4008-8994d2221209',
                'E9A2':'292f58db-4c17-89a7-b1c0-ba988f0e9d98',
                'E9A3':'dcde7346-4085-de4f-c463-2489ed47983b',
                'V25A1':'476b0893-4c2e-abd6-c5fe-708facff0772',
                'V25A2':'16118998-4705-5813-86dd-0292a2439d90',
                'V25A3':'aef237a0-494d-3a14-a1c8-ec8de84e309c',
                'V25A4':'ac12e9b3-47e6-9599-8fa1-0bb473e5efc7',
                'V25A5':'5adc33fa-4f30-2899-f131-6fba64c5dd3a',
                'V25A6':'4c4b8cff-43eb-13d3-8f14-96b783c90cd2',
                'V26A1':'3ea2b318-423b-cf86-25da-7cbb0eefbe2d',
                'V26A2':'9d85c932-4820-c060-09c3-668636d4df1b',
                'V26A3':'ce2783e8-44fc-dd48-3da3-33b5ba6c4a22',
                'V26A4':'4f0864e2-40af-28a4-de2c-0e9e64e75f23'
}
    ids = str(ids)
    ids = ids.replace("#","%23")
    ep_act_code = episode[ep_act]
    link = f'https://tracker.gg/valorant/profile/riot/{ids}/overview?platform=pc&playlist=competitive&season={ep_act_code}'
    return link
