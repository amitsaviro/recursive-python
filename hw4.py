import copy

def lightbulb_solver(lightbulb_array, target_array):
    """
    check if array of bool can switch by clicks to another one.
    all click change the specific index and the neighbors; recursion way
    :param lightbulb_array: the changing array
    :param target_array: the target array after switch
    :return: True if its possible and False if not
    """
    return lightbulb_solver_recursive(lightbulb_array, target_array, 0)

def lightbulb_solver_recursive(lightbulb_array, target_array, index):
    """
    recursive function for lightbulb_solver
    :param lightbulb_array: the changing array
    :param target_array: the target array after switch
    :param index: index for step of the recursion
    :return: True if its possible and False if not
    """
    if lightbulb_array == target_array: #if succeed return true
        return True
    if index >= len(lightbulb_array): #out of index-false
        return False

    updated_array = copy.deepcopy(lightbulb_array) #copy the array to not change the original

    # check the path without clicking this index
    if lightbulb_solver_recursive(updated_array, target_array, index + 1):
        return True

    # check the path with clicking this index
    toggle_light(updated_array, index)
    if lightbulb_solver_recursive(updated_array, target_array, index + 1):
        return True

    return False

def toggle_light(lights, index):
    """
    toggle the light from true to false and false to true
    :param lights: list of bool
    :param index: the index of the clicking
    :return: updated list
    """
    lights[index] = not lights[index] #change the index position
    if index > 0:
        lights[index - 1] = not lights[index - 1] #if is not the first one - change the light from left
    if index < len(lights) - 1: #if is not the last one - change the light from right
        lights[index + 1] = not lights[index + 1]



def lightbulb_solver_with_steps(lightbulb_array, target_array):
    """
    check if array of bool can switch by clicks to another one.
    all click change the specific index and the neighbors; recursion way
    :param lightbulb_array: the changing array
    :param target_array: the target array after switch
    :return: list of the index wes clicked or -1 if it is not possible
    """
    # initialize the recursive helper function with an empty list and start at index 0
    return helper(lightbulb_array, target_array, [], 0)


def helper(lightbulb_array, target_array, index_list, idx):
    """
    recursive function for lightbulb_solver_with_steps
    :param lightbulb_array: the changing array
    :param target_array: the target array after switch
    :param index_list: empty list for the index
    :param idx: index for step of the recursion
    :return: list of the index was clicked
    """
    if lightbulb_array == target_array:
        return index_list  # return the list of indices clicked to reach the target

    if idx >= len(lightbulb_array):
        return [-1]  # no more switches to check

    updated_array = copy.deepcopy(lightbulb_array)  # copy the array to not change the original

    # check the path without clicking this index
    result = helper(updated_array, target_array, index_list, idx + 1)
    if result != [-1]:
        return result

    # check the path with clicking this index
    toggle_light(updated_array, idx)
    if not index_list or idx > index_list[-1]:  # make sure indices from smallest to biggest
        new_index_list = index_list + [idx]  # add the clicked index to the list
    result = helper(updated_array, target_array, new_index_list, idx + 1)

    return result

############ 2 ################

def divide_pancakes_extended(pancakes, total_size):
    """
    function that divide list of int to the max small lists
    with sun of total size and return the value of the max options
    :param pancakes: list of int
    :param total_size: int-the target
    :return: the value of the max divide options
    """
    def short_combination(pancakes, total_size):
        """
        find the shorted combination per number
        :param pancakes: list of int
        :param total_size: int-the target
        :return: shorted combination or None
        """
        def helper(index, total_size):
            """
            helper recursive function that check the shorted combination per number
            :param index: for the recursive loop
            :param total_size: int-the target
            :return: the shorted combination
            """
            # if total size-0 return empty list
            if total_size == 0:
                return []
            # if the sum is more than total size or out of index in the list return None
            if total_size < 0 or index >= len(pancakes):
                return None

            # try including the current pancake
            with_index = helper(index + 1, total_size - pancakes[index])
            if with_index is not None:
                with_index = [pancakes[index]] + with_index

            # try without the current pancake
            without_index = helper(index + 1, total_size)

            # if one option is None, return the other
            if with_index is None:
                return without_index
            if without_index is None:
                return with_index

            # return the shortest valid combination
            if len(with_index) < len(without_index):
                return with_index
            else:
                return without_index

        return helper(0, total_size)

    def all_combinations(pancakes, total_size, sum_list=None):
        """
        recursive function that used the other function and set the shorted combination,
         checked it is not duplicate and put it in the new list.
        :param pancakes: list of int.
        :param total_size: int-the target
        :param sum_list: list of the valid lists.
        :return: len of the list with the valid lists
        """
        if sum_list is None: #if its none return an empty list to the main function
            sum_list = []

        combination = short_combination(pancakes, total_size) #call to the function that take the shorted conbination
        if combination:
            # append the combination to the results list
            sum_list.append(combination)

            # remove used pancakes from the remaining list by copy and for loop
            remaining = copy.deepcopy(pancakes)
            for pancake in combination:
                remaining.remove(pancake)

            # recursively find more combinations with the remaining pancakes
            return all_combinations(remaining, total_size, sum_list)

        # return the results
        return sum_list

    return len(all_combinations(pancakes, total_size)) #return of the main function-the lem of the list of lists



########### part 3 ##########
def create_word(cards, words):
    """
    function that get a list of letters and dictionary of words
     and scores per word and return the word with the highest score you can get
    :param cards: list of letters
    :param words: dictionary of words and score
    :return: the word with the highest score you can get
    """

    def check_word(word, remaining_cards, index=0):
        """
        get a word and checked in a recursive way by index and remaining list of letter
        if it is possible to build it.
        :param word: word from the dictionary
        :param remaining_cards: list of the letter that still exist
        :param index: index for recursive way
        :return: boolean that say True if the word exist in the list of letter and False if not
        """
        # finish all the letters in the specific word-return True
        if index == len(word):
            return True

        def recursive_find(letter, remaining_cards, current_index=0):
            """
            recursive way to find if letter inside the list
            :param letter: specific letter
            :param remaining_cards: the letter we did not checked yet
            :param current_index: index for the recursive
            :return: bool if the letter exist or not
            """
            if current_index == len(remaining_cards):  #end of the list without find it
                return False
            if remaining_cards[current_index] == letter:  # find the letter
                return True
            return recursive_find(letter, remaining_cards, current_index + 1)  # recursive call

        if not recursive_find(word[index], remaining_cards): #if the letter is not in the list (checked by the recursive function) can not build this word
            return False

        #remove this letter and continue to the next
        remaining_cards.remove(word[index])
        return check_word(word, remaining_cards, index + 1)

    def helper_words(cards, words, best_word=None, best_score=0):
        """
        helper function with recursive call that send the words to the check_word function and get True or False
        this function checked which one from the words that return True have the high score and return it
        :param cards: list of letters
        :param words: dictionary of words and score
        :param best_word: default-None, get the best word it can create from dictionary
        :param best_score: default-0, get the highest score from the best word
        :return: list-best_word and int best_score
        """
        #finish to check all words, return the word with the highest score and the score
        if not words:
            return best_word, best_score

        word, score = words.popitem() #take a couple of things from the dictionary - word and score

        # if check word function with the word and copy of the list (for unchanging the original) return True
        if check_word(word, cards.copy()):
            if score > best_score:
                best_word, best_score = word, score

        # recursive call for check all the words in dictionary
        return helper_words(cards, words, best_word, best_score)

    return helper_words(cards, words.copy())  #call the helper function from the main function

