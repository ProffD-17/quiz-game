// show questions from the selected group and difficulty

// helper functions
import { display_question_info } from "./helpers.js";
import { reset_flashcard } from "./helpers.js";

// get the question
import { question } from "./status.js";
import { update_question } from "./status.js";


async function get_question_by_category() {
    const res = await fetch(`https://anyguesser.com/api/v1/questions?amount=1&group=${group_name}&difficulty=${difficulty.toString()}`);
    const res_json = await res.json();
    let new_question = res_json['questions'][0];
    update_question(new_question);
    return new_question;
}


export async function new_group_question() {
    reset_flashcard();
    let new_question = await get_question_by_category();
    display_question_info(new_question);
    console.log(question['answer']);
}


if (gamemode === 'group') {
    new_group_question();
}

