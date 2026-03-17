document.addEventListener("DOMContentLoaded", function () {

  const admins = [
    { username: "admin", password: "admin123" },
    { username: "yash", password: "ngo2025" }
  ];

  const loginForm = document.getElementById("loginForm");

  if (loginForm) {
    loginForm.addEventListener("submit", function (e) {
      e.preventDefault();

      const username = document.getElementById("username").value.trim();
      const password = document.getElementById("password").value.trim();

      const validUser = admins.find(
        admin => admin.username === username && admin.password === password
      );

      if (validUser) {
        window.location.href = "admin-dashboard.html";
      } else {
        document.getElementById("error").innerText =
          "Invalid username or password";
      }
    });
  }

});
document.addEventListener("DOMContentLoaded", function () {

  const admins = [
    { username: "admin", password: "admin123" },
    { username: "yash", password: "ngo2025" }
  ];

  const loginForm = document.getElementById("loginForm");

  if (loginForm) {
    loginForm.addEventListener("submit", function (e) {
      e.preventDefault();

      const username = document.getElementById("username").value.trim();
      const password = document.getElementById("password").value.trim();

      const validUser = admins.find(
        admin => admin.username === username && admin.password === password
      );

      if (validUser) {
        window.location.href = "admin-dashboard.html";
      } else {
        document.getElementById("error").innerText =
          "Invalid username or password";
      }
    });
  }

});


// ================= ACTIVITY MODAL CODE =================

const activitiesData = {
study: {
  title: "Study Classes",
  description: `
    <ul>
      <li>Daily structured academic sessions for students from 1st to 7th standard.</li>
      <li>Focus on strengthening foundational concepts in Mathematics, English, Science and Social Studies.</li>
      <li>Homework guidance and doubt-solving sessions to ensure clarity of topics taught in school.</li>
      <li>Small batch teaching to provide individual attention to every child.</li>
      <li>Regular revision tests and performance tracking to monitor progress.</li>
      <li>Personalized mentoring for students who require additional support.</li>
      <li>Encouragement of reading habits through guided reading sessions.</li>
      <li>Development of writing and communication skills.</li>
      <li>Building confidence in classroom participation.</li>
      <li>Preparation for school examinations and scholarship exams.</li>
    </ul>
  `,
    images: [
      "assets/education0.jpg",
      "assets/children12.jpg",
      "assets/children1.jpg",
      "assets/education.jpg",
      "assets/study.jpg"
    ]
  },
  special: {
    title: "Special Classes",
        description: `
      <ul>
        <li>Advanced academic support for students from 8th to 10th standard.</li>
        <li>Structured board examination preparation programs.</li>
        <li>Extra coaching in Mathematics, Science and English.</li>
        <li>Time management and exam strategy workshops.</li>
        <li>Career counseling and future planning guidance.</li>
        <li>Competitive exam awareness sessions.</li>
        <li>Scholarship exam preparation support.</li>
        <li>Confidence building through public speaking activities.</li>
        <li>Mentorship from experienced educators.</li>
        <li>Continuous academic performance monitoring.</li>
      </ul>
    `,
    images: [
      "assets/education0.jpg",
      "assets/children12.jpg",
      "assets/children1.jpg",
      "assets/education.jpg",
      "assets/study.jpg"
    ]
  },
    Remedial: {
    title: "Remedial Classes",
    description: `
      <ul>
        <li>Special learning support for academically weaker students.</li>
        <li>Identification of learning gaps through assessment tests.</li>
        <li>Concept clarity sessions with simplified teaching methods.</li>
        <li>Individual attention and one-on-one mentoring.</li>
        <li>Confidence building through gradual academic improvement.</li>
        <li>Interactive teaching techniques for better understanding.</li>
        <li>Regular monitoring and feedback.</li>
        <li>Support for slow learners to match mainstream curriculum.</li>
        <li>Encouraging positive learning habits.</li>
        <li>Motivational sessions to reduce academic anxiety.</li>
      </ul>
    `,
    images: [
      "assets/education0.jpg",
      "assets/children12.jpg",
      "assets/children1.jpg",
      "assets/education.jpg",
      "assets/study.jpg"
    ]
  },
    Nutrition: {
    title: "Nutrition program",
    description: `
      <ul>
        <li>Provision of balanced and nutritious daily meals.</li>
        <li>Regular health and growth monitoring.</li>
        <li>Awareness sessions on hygiene and sanitation.</li>
        <li>Education on healthy eating habits.</li>
        <li>Prevention of malnutrition among underprivileged children.</li>
        <li>Periodic health check-ups by medical professionals.</li>
        <li>Monitoring height and weight development.</li>
        <li>Support for economically disadvantaged families.</li>
        <li>Promoting physical wellbeing and immunity.</li>
        <li>Encouraging healthy lifestyle practices.</li>
      </ul>
    `,
    images: [
      "assets/education0.jpg",
      "assets/children12.jpg",
      "assets/children1.jpg",
      "assets/education.jpg",
      "assets/study.jpg"
    ]
  },
    Computer: {
    title: "Computer Classes",
    description: `
      <ul>
        <li>Basic computer literacy training.</li>
        <li>Hands-on practice in MS Word, Excel and PowerPoint.</li>
        <li>Introduction to internet and digital awareness.</li>
        <li>Safe internet usage education.</li>
        <li>Typing skill development sessions.</li>
        <li>Basic coding and logical thinking exercises.</li>
        <li>Use of educational software and tools.</li>
        <li>Digital literacy for modern education needs.</li>
        <li>Practical lab-based training.</li>
        <li>Preparing students for technology-driven careers.</li>
      </ul>
    `,
    images: [
      "assets/education0.jpg",
      "assets/children12.jpg",
      "assets/children1.jpg",
      "assets/education.jpg",
      "assets/study.jpg"
    ]
  },
    Football: {
    title: "Football Coaching",
     description: `
      <ul>
        <li>Professional football training sessions.</li>
        <li>Physical fitness and stamina development.</li>
        <li>Teamwork and coordination exercises.</li>
        <li>Participation in local tournaments and matches.</li>
        <li>Leadership and discipline building.</li>
        <li>Skill enhancement through regular practice.</li>
        <li>Agility and strength training drills.</li>
        <li>Encouraging sportsmanship and fair play.</li>
        <li>Promoting healthy and active lifestyles.</li>
        <li>Confidence building through sports achievements.</li>
      </ul>
    `,
    images: [
      "assets/education0.jpg",
      "assets/children12.jpg",
      "assets/children1.jpg",
      "assets/education.jpg",
      "assets/study.jpg"
    ]
  },
    Yoga: {
    title: "Yoga Classes",
    description: `
      <ul>
        <li>Regular yoga sessions for physical fitness.</li>
        <li>Breathing exercises for stress relief.</li>
        <li>Improving flexibility and posture.</li>
        <li>Enhancing concentration and focus.</li>
        <li>Mindfulness and mental wellbeing practices.</li>
        <li>Encouraging healthy daily routines.</li>
        <li>Building emotional stability.</li>
        <li>Promoting holistic health.</li>
        <li>Developing discipline through structured practice.</li>
        <li>Improving overall physical and mental balance.</li>
      </ul>
    `,
    images: [
      "assets/education0.jpg",
      "assets/children12.jpg",
      "assets/children1.jpg",
      "assets/education.jpg",
      "assets/study.jpg"
    ]
  },
    Steching: {
    title: "Steching Classes",
    description: `
      <ul>
        <li>Creative drawing and painting sessions.</li>
        <li>Introduction to basic art techniques.</li>
        <li>Encouraging imaginative expression.</li>
        <li>Participation in art competitions.</li>
        <li>Developing fine motor skills.</li>
        <li>Exploring different artistic styles.</li>
        <li>Building confidence through art exhibitions.</li>
        <li>Stress relief through creative activities.</li>
        <li>Enhancing creativity and innovation.</li>
        <li>Promoting artistic talent development.</li>
      </ul>
    `,
    images: [
      "assets/education0.jpg",
      "assets/children12.jpg",
      "assets/children1.jpg",
      "assets/education.jpg",
      "assets/study.jpg"
    ]
  },
    chess: {
    title: "Chess Classes",
      description: `
      <ul>
        <li>Basic to advanced chess training.</li>
        <li>Developing logical thinking skills.</li>
        <li>Enhancing concentration and patience.</li>
        <li>Strategic planning and tactical exercises.</li>
        <li>Participation in chess tournaments.</li>
        <li>Improving analytical abilities.</li>
        <li>Building mental discipline.</li>
        <li>Encouraging decision-making skills.</li>
        <li>One-on-one mentoring for skill enhancement.</li>
        <li>Promoting intellectual development.</li>
      </ul>
    `,
    images: [
      "assets/education0.jpg",
      "assets/children12.jpg",
      "assets/children1.jpg",
      "assets/education.jpg",
      "assets/study.jpg"
    ]
  },
};

// ===== FULL CONTROL SLIDER =====

let sliderInterval;
let currentIndex = 0;
let isDragging = false;
let startX = 0;
let currentTranslate = 0;

function openActivity(type) {

  const modal = document.getElementById("activityModal");
  const title = document.getElementById("modalTitle");
  const desc = document.getElementById("modalDescription");
  const slidesContainer = document.getElementById("slidesContainer");

  const data = activitiesData[type];

  title.textContent = data.title;
  desc.innerHTML = data.description;

  slidesContainer.innerHTML = "";

  const images = [...data.images, ...data.images];

  images.forEach(img => {
    const image = document.createElement("img");
    image.src = img;
    slidesContainer.appendChild(image);
  });

  modal.style.display = "flex";

  currentIndex = 0;
  currentTranslate = 0;
  slidesContainer.style.transform = "translateX(0px)";

  startAutoSlide();
  enableDrag(slidesContainer);
}

function closeModal() {
  document.getElementById("activityModal").style.display = "none";
  clearInterval(sliderInterval);
}

function startAutoSlide() {

  const slidesContainer = document.getElementById("slidesContainer");
  const slideWidth = slidesContainer.children[0].offsetWidth + 20; // spacing included

  clearInterval(sliderInterval);

  sliderInterval = setInterval(() => {

    currentIndex++;
    currentTranslate = -currentIndex * slideWidth;

    slidesContainer.style.transition = "transform 0.5s ease";
    slidesContainer.style.transform =
      `translateX(${currentTranslate}px)`;

    if (currentIndex >= slidesContainer.children.length / 2) {
      setTimeout(() => {
        slidesContainer.style.transition = "none";
        currentIndex = 0;
        currentTranslate = 0;
        slidesContainer.style.transform = "translateX(0px)";
      }, 500);
    }

  }, 2500);
}
function enableDrag(slidesContainer) {

  let moveX = 0;

  slidesContainer.onmousedown = function (e) {

    isDragging = true;
    startX = e.pageX;
    slidesContainer.style.transition = "none";
    clearInterval(sliderInterval);
  };

  document.onmousemove = function (e) {

    if (!isDragging) return;

    moveX = e.pageX - startX;

    slidesContainer.style.transform =
      `translateX(${currentTranslate + moveX}px)`;
  };

  document.onmouseup = function () {

    if (!isDragging) return;
    isDragging = false;

    const slideWidth =
      slidesContainer.children[0].offsetWidth + 20;

    if (Math.abs(moveX) > slideWidth / 4) {
      currentIndex += moveX < 0 ? 1 : -1;
    }

    currentTranslate = -currentIndex * slideWidth;

    slidesContainer.style.transition = "transform 0.4s ease";
    slidesContainer.style.transform =
      `translateX(${currentTranslate}px)`;

    moveX = 0;

    startAutoSlide();
  };

}

