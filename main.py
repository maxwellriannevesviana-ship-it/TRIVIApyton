
import requests
import random
import html

def fetch_tradutor(text):
    url = 'https://clients5.google.com/translate_a/t?client=dict-chrome-ex&sl=auto&tl=pt-BR&q=' + html.unescape(text)
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()

        return data[0][0]
    else:
        print(f"Error: Unable to fetch data (Status code: {response.status_code})")
        return html.unescape(text)

def main():
    
    print(" Bem-vindo ao Jogo de Trivia!")
    print("Selecione a dificuldade:")
    print("1. Fácil (easy)")
    print("2. Médio (medium)")
    print("3. Difícil (hard)")
    diff_map = {'1': 'easy', '2': 'medium', '3': 'hard', 'easy': 'easy', 'medium': 'medium', 'hard': 'hard'}
    difficulty = input("Digite o número ou nome da dificuldade: ").lower()
    while difficulty not in diff_map:
        difficulty = input("Dificuldade inválida. Digite 1, 2, 3 ou easy, medium, hard: ").lower()
    difficulty = diff_map[difficulty]

    url = f"https://opentdb.com/api.php?amount=5&difficulty={difficulty}&type=multiple"
    try:
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()
        questions = data.get('results', [])
    except Exception as e:
        print(f"Erro ao buscar perguntas: {e}")
        return

    if not questions:
        print("Nenhuma pergunta encontrada. Tente novamente mais tarde.")
        return

    score = 0
    total_questions = len(questions)

    for i, q in enumerate(questions, 1):
        print(f"Questão {i}:")
        # Tradução com tratamento de erro
        try:
            question = fetch_tradutor(q['question'])
        except Exception:
            question = q['question']
        try:
            correct_answer = fetch_tradutor(q['correct_answer'])
        except Exception:
            correct_answer = q['correct_answer']
        incorrect_answers = []
        for ans in q['incorrect_answers']:
            try:
                incorrect_answers.append(fetch_tradutor(ans))
                
            except Exception:
                incorrect_answers.append(ans)
        options = incorrect_answers + [correct_answer]
        random.shuffle(options)
        
        print(question)
        for j, option in enumerate(options, 1):
            print(f"{j}. {option}")

        user_choice = None
        while user_choice is None:
            try:
                user_choice = int(input("Sua resposta (número): ")) - 1
                if user_choice < 0 or user_choice >= len(options):
                    print("Resposta inválida. Digite um número entre 1 e", len(options))
                    user_choice = None
            except ValueError:
                print("Entrada inválida. Digite apenas o número da opção.")

        if options[user_choice] == correct_answer:
            print("\033[92mCorreto!\033[0m")
            score += 1
        else:
            print(f"\033[91mIncorreto!\033[0m A resposta correta era: \033[1m{correct_answer}\033[0m")

   
    print(f"Placar final: {score}/{total_questions}")
    if score == total_questions:
        print("Parabéns! Você acertou tudo!")
    elif score >= total_questions // 2:
        print("Bom trabalho!")
    else:
        print("Tente novamente!")

if __name__ == "__main__":
    main()



