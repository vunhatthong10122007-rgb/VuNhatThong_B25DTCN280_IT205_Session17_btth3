from itertools import combinations


def check_string(string):
    while True:
        string_out = input(f'vui lòng nhập {string}: ').strip()
        if not string_out:
            print(f'{string} không hợp lệ, vui lòng nhập lại')
            continue
        return string_out


def check_int(string, left=None, right=None):
    while True:
        try:
            if left is None and right is None:
                return int(input(f'nhập {string}: '))

            if left is not None and right is not None:
                int_out = int(
                    input(f'nhập {string} trong khoảng {left}-{right}: '))
                if int_out < left or int_out > right:
                    print(
                        f'nhập {string} trong khoảng {left}-{right}, nhập lại')
                    continue
                return int_out

            if left is None and right is not None:
                int_out = int(
                    input(f'nhập {string} không được lớn hơn {right}: '))
                if int_out > right:
                    print(
                        f'nhập {string} không được lớn hơn {right}, nhập lại')
                    continue
                return int_out

            if left is not None and right is None:
                int_out = int(
                    input(f'nhập {string} không được bé hơn {left}: '))
                if int_out < left:
                    print(
                        f'nhập {string} không được bé hơn {left}, nhập lại')
                    continue
                return int_out

        except ValueError:
            print('vui lòng nhập số')


def remove_duplicate_teams(teams):
    unique_teams = []
    for team in teams:
        if team not in unique_teams:
            unique_teams.append(team)
    return unique_teams


def input_teams():
    print('--- NHẬP DANH SÁCH ---')
    teams = check_string('các đội (cách nhau bởi dấu phẩy)')
    teams_list = [team.strip().upper() for team in teams.split(',')]
    teams_list = remove_duplicate_teams(teams_list)
    print(f'Đã ghi nhận {len(teams_list)} đội: {teams_list}')
    return teams_list


def create_schedule(teams_list):
    if len(teams_list) < 2:
        print('Lỗi: Cần tối thiểu 2 đội để tạo lịch thi đấu.')
        return []

    matches = [
        f'{team1} vs {team2}'
        for team1, team2 in combinations(teams_list, 2)
    ]

    print('--- LỊCH THI ĐẤU VÒNG BẢNG ---')
    for index, match in enumerate(matches, start=1):
        print(f'{index}. {match}')

    print(f'Tổng số trận đấu: {len(matches)} trận.')
    return matches


def create_match_id(matches):
    if not matches:
        print('Vui lòng tạo lịch thi đấu trước khi sinh mã ID.')
        return

    print('--- MÃ TRẬN ĐẤU (MATCH ID) ---')

    for index, match in enumerate(matches, start=1):
        team1, team2 = match.split(' vs ')

        code1 = f'{team1[:3]:X<3}'
        code2 = f'{team2[:3]:X<3}'

        match_id = f'M{index:02d}-{code1}-{code2}'

        print(f'Trận {index} ({match}) -> ID: {match_id}')


def display_menu():
    print('\n============= ESPORTS MATCHMAKER =============')
    print('1. Nhập danh sách Đội tuyển')
    print('2. Tạo lịch thi đấu (Combinations)')
    print('3. Tạo mã trận đấu tự động (F-String & Cắt chuỗi)')
    print('4. Đóng hệ thống')
    print('==============================================')


def main():
    teams_list = []
    match_schedule = []

    while True:
        display_menu()

        choice = check_int('chức năng', 1, 4)

        if choice == 1:
            teams_list = input_teams()

        elif choice == 2:
            match_schedule = create_schedule(teams_list)

        elif choice == 3:
            create_match_id(match_schedule)

        else:
            print('Đóng hệ thống thành công.')
            break


main()