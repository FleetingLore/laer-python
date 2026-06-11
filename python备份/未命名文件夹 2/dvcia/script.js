var secretNumber = Math.floor(Math.random() * 10000) + 1;
var attempts = 0;

function checkGuess() {
    var userGuess = document.getElementById("guess").value;
    attempts++;
    if (userGuess == secretNumber) {
        document.getElementById("result").innerHTML = "尝试了 " + attempts + " 次之后，你猜到了" + secretNumber + "。";
    } else if (userGuess < secretNumber) {
        document.getElementById("result").innerHTML = userGuess + "太低了。继续。";
    } else if (userGuess > secretNumber) {
        document.getElementById("result").innerHTML = userGuess + "太高了。继续。";
    }
    document.getElementById("guess").value = ""; // 清空输入框
}

// 添加事件监听器，监听回车键
document.getElementById('guess').addEventListener('keypress', function(event) {
    if (event.keyCode === 13) { // 回车键的键码是13
        event.preventDefault(); // 阻止默认行为
        checkGuess();
    }
});
