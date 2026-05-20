import random

class CatDB:
    cat = [{}]
    day = 0
    cat_image = 'images/funny_cat.webp'

    @staticmethod
    def cat_img():
        if CatDB.cat[0]['sleeping']:
            CatDB.cat_image = 'images/sleep_cat.webp'
        elif CatDB.cat[0]['happiness'] == 0:
            CatDB.cat_image = 'images/angry_cat.webp'
        elif CatDB.cat[0]['satiety'] < 30:
            CatDB.cat_image = 'images/hungry_cat.webp'
        else:
            CatDB.cat_image = 'images/funny_cat.webp'

    @staticmethod
    def validate_stats():
        if CatDB.cat[0]['happiness'] < 0:
            CatDB.cat[0]['happiness'] = 0
        elif CatDB.cat[0]['happiness'] > 100:
            CatDB.cat[0]['happiness'] = 100
        if CatDB.cat[0]['satiety'] < 0:
            CatDB.cat[0]['satiety'] = 0
        elif CatDB.cat[0]['satiety'] > 100:
            CatDB.cat[0]['satiety'] = 100

    @staticmethod
    def play():
        if CatDB.cat[0]['sleeping'] == False:
            if random.randint(1, 3) == 1:
                CatDB.cat[0]['happiness'] = 0
            else:
                    CatDB.cat[0]['happiness'] += 15
                    CatDB.cat[0]['satiety'] -= 10

        else:
            CatDB.cat[0]['sleeping'] = False
            CatDB.cat[0]['happiness'] -= 5
        CatDB.cat_img()
        CatDB.validate_stats()

    @staticmethod
    def feed():
            if CatDB.cat[0]['satiety'] == 100:
                CatDB.cat[0]['happiness'] -= 30
                CatDB.cat[0]['satiety'] += 0
            else:
                CatDB.cat[0]['happiness'] += 5
                CatDB.cat[0]['satiety'] += 15
            CatDB.cat_img()
            CatDB.validate_stats()




    @staticmethod
    def sleep():
        CatDB.cat[0]['sleeping'] = True
        CatDB.cat_img()
        CatDB.validate_stats()


    @staticmethod
    def wake():
        if CatDB.day == 365:
            CatDB.day = 0
            CatDB.cat[0]['age'] += 1
        CatDB.day += 1
        CatDB.cat[0]['sleeping'] = False
        CatDB.cat_img()
        CatDB.validate_stats()





