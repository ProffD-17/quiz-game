// logic for next question button

// let user skip or move on to next question
import { check_for_skip } from "./marker.js";
import { new_random_question } from "./random_question.js";
import { new_group_question } from "./question_by_group.js";
// display a new question when user clicks next question button
next_question_btn.addEventListener('click', () => {
    check_for_skip();
    if (gamemode === 'random') {
        new_random_question();
    } else if (gamemode === 'group') {
        new_group_question();
    }
    // allow user to submit answer
    check_answer_btn.classList.remove('hide');
    check_answer_btn.textContent = 'Reveal answer';
});