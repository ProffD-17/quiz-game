// global variables
let streak = 0;
let top_streak = 0;


function update_streak() {
    streak_p.innerHTML = 'Streak: ' + streak.toString();
    if (streak > top_streak) {
        top_streak = streak;
        top_streak_p.innerHTML = 'Top streak: ' + top_streak.toString();
        update_top_streak_db();
    }
    update_streak_db();
}

export function reset_streak() {
    streak = 0;
    update_streak();
}

export function increment_streak() {
    streak = streak + 1; // HOW DOES ++ WORK IN THIS LANGUAGE?!
    update_streak();
}

async function update_top_streak_db() {
    const response = await fetch('/update_top_streak', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },   
        body: JSON.stringify({
            user_id: user_id,
            new_top_streak: top_streak
        })
    });
    let res_json = await response.json()
    console.log('Response:    ', res_json);
}

async function update_streak_db() {
    const response = await fetch('/update_streak', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },   
        body: JSON.stringify({
            user_id: user_id,
            new_streak: streak
        })
    });
    let res_json = await response.json()
    console.log('Response:    ', res_json);
}


// get users streaks from db so they aernt reset every time
export async function set_streaks_from_db() {
    console.log(user_id);
    const res = await fetch(`/check_streak_info?user_id=${user_id}`);
    const streak_info = await res.json();
    console.log(streak_info);
    streak = streak_info['streak'];
    top_streak = streak_info['top_streak'];
    streak_p.textContent = `Streak: ${streak}`;
    top_streak_p.textContent = `Top streak: ${top_streak}`;
}
set_streaks_from_db();