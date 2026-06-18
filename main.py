from abc import ABC, abstractmethod


class Equipment(ABC):

    def __init__(self, name, base_damage, upgrade_level):
        self.name = name
        self.base_damage = base_damage
        self.upgrade_level = upgrade_level


    @abstractmethod
    def calculate_total_damage(self):
        pass


    def __gt__(self, other):

        if not isinstance(other, Equipment):
            print("Chỉ có thể so sánh giữa các trang bị!")
            return False

        return (
            self.calculate_total_damage()
            >
            other.calculate_total_damage()
        )



class Weapon(Equipment):

    def __init__(self, name, base_damage, upgrade_level):

        super().__init__(
            name,
            base_damage,
            upgrade_level
        )


    def calculate_total_damage(self):

        return (
            self.base_damage
            +
            self.upgrade_level * 10
        )


    def __add__(self, other):

        if not isinstance(other, Equipment):

            print(
                "Chỉ có thể dung hợp giữa các trang bị!"
            )

            return None


        return Weapon(
            f"Fusion({self.name} + {other.name})",
            self.base_damage + other.base_damage,
            self.upgrade_level + other.upgrade_level
        )



class MagicMixin:

    def __init__(self, magic_power):

        self.magic_power = magic_power


    def cast_glow(self):

        print(
            f"{self.name} phát sáng ma thuật!"
        )



class MagicSword(Weapon, MagicMixin):

    def __init__(
        self,
        name,
        base_damage,
        upgrade_level,
        magic_power
    ):

        Weapon.__init__(
            self,
            name,
            base_damage,
            upgrade_level
        )

        MagicMixin.__init__(
            self,
            magic_power
        )


    def calculate_total_damage(self):

        return (
            self.base_damage
            +
            self.upgrade_level * 10
            +
            self.magic_power
        )



inventory = []



def show_inventory():

    print(
        "\n--- KHO VŨ KHÍ CỦA NGƯỜI CHƠI ---"
    )


    if not inventory:

        print(
            "Kho vũ khí hiện đang trống."
        )

        return


    for index, item in enumerate(inventory):

        print(
            f"{index+1}. "
            f"{item.name} | "
            f"{type(item).__name__} | "
            f"Cấp: {item.upgrade_level} | "
            f"Sát thương: {item.calculate_total_damage()}"
        )



def create_weapon():

    print(
        "\n--- RÈN VŨ KHÍ VẬT LÝ ---"
    )

    name = input("Tên vũ khí: ")

    damage = int(
        input("Sát thương gốc: ")
    )

    level = int(
        input("Cấp cường hóa: ")
    )


    if damage <= 0 or level <= 0:

        print(
            "Giá trị phải lớn hơn 0!"
        )

        return


    weapon = Weapon(
        name,
        damage,
        level
    )

    inventory.append(weapon)

    print(
        "Rèn Weapon thành công!"
    )



def create_magic():

    print(
        "\n--- RÈN KIẾM MA THUẬT ---"
    )


    name = input("Tên kiếm: ")

    damage = int(
        input("Sát thương gốc: ")
    )

    level = int(
        input("Cấp cường hóa: ")
    )

    magic = int(
        input("Sức mạnh phép thuật: ")
    )


    if damage <= 0 or level <= 0 or magic <= 0:

        print(
            "Giá trị phải lớn hơn 0!"
        )

        return


    sword = MagicSword(
        name,
        damage,
        level,
        magic
    )


    inventory.append(sword)


    print(
        "Rèn MagicSword thành công!"
    )



def compare_weapon():

    if len(inventory) < 2:

        print(
            "Cần ít nhất 2 vũ khí!"
        )

        return


    a = inventory[0]
    b = inventory[1]


    print(
        f"{a.name}: {a.calculate_total_damage()}"
    )

    print(
        f"{b.name}: {b.calculate_total_damage()}"
    )


    if a > b:

        print(
            f"{a.name} mạnh hơn {b.name}"
        )

    elif b > a:

        print(
            f"{b.name} mạnh hơn {a.name}"
        )

    else:

        print(
            "Hai vũ khí ngang sức"
        )



def fusion():

    if len(inventory) < 2:

        print(
            "Cần ít nhất 2 vũ khí!"
        )

        return


    a = inventory.pop(0)
    b = inventory.pop(0)


    new_weapon = a + b


    inventory.append(
        new_weapon
    )


    print(
        f"Dung hợp thành công: {new_weapon.name}"
    )



while True:

    print(
        """
===== LÒ RÈN VŨ KHÍ RIKKEI STUDIOS =====
1. Xem kho vũ khí
2. Rèn Weapon
3. Rèn MagicSword
4. Thẩm định vũ khí
5. Dung hợp vũ khí
6. Thoát
"""
    )


    choice = input(
        "Chọn: "
    )


    if choice == "1":

        show_inventory()


    elif choice == "2":

        create_weapon()


    elif choice == "3":

        create_magic()


    elif choice == "4":

        compare_weapon()


    elif choice == "5":

        fusion()


    elif choice == "6":

        print(
            "Thoát Lò Rèn. Hẹn gặp lại Anh hùng!"
        )

        break