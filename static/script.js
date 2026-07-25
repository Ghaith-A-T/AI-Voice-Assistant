const recordBtn = document.getElementById("recordBtn");
const playBtn = document.getElementById("playBtn");

const speechText = document.getElementById("speechText");
const aiResponse = document.getElementById("aiResponse");


let audio = null;


// تسجيل الصوت وإرسال الطلب
recordBtn.addEventListener("click", async () => {

    recordBtn.innerHTML = "🔴 Recording...";

    speechText.value = "جاري التسجيل...";
    aiResponse.value = "جاري التفكير...";


    try {

        const response = await fetch("/record", {
            method: "POST"
        });


        const data = await response.json();


        if (data.text) {
            speechText.value = data.text;
        }


        if (data.response) {

            aiResponse.value = data.response;

            // تشغيل الصوت تلقائياً
            playResponse();

        }


    } catch (error) {

        console.log(error);

        speechText.value = "حدث خطأ أثناء التسجيل";

    }


    recordBtn.innerHTML = "🎤 Start Recording";

});



// دالة تشغيل الصوت
async function playResponse() {

    try {

        const response = await fetch("/speak", {
            method: "POST"
        });


        const blob = await response.blob();


        const url = URL.createObjectURL(blob);


        audio = new Audio(url);


        audio.play();


    } catch(error) {

        console.log(error);

    }

}



// زر التشغيل اليدوي
playBtn.addEventListener("click", () => {

    playResponse();

});