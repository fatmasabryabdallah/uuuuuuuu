from pathlib import Path
import re

updates = {
    Path(r'd:\vertual 11\staff3.html'): '''<script>
// بيانات المواد والدكاترة للفرقة الثالثة
const subjects = [
  {
    name: "Advanced Programming in C",
    teachers: [
      { name: "د/ دينا عبد الحفيظ", img: "images/dr_dina.png", office: "307" },
      { name: "م/ فاطمة إبراهيم", img: "images/dr_fatma.png", office: "302" }
    ]
  },
  {
    name: "Computer Graphics",
    teachers: [
      { name: "ا.م.د/ اشرف عبد العزيز", img: "images/dr_ashraf.png", office: "311" },
      { name: "م/ سارة عبد الرحمن", img: "images/dr_sara.png", office: "318" }
    ]
  },
  {
    name: "Data Communication",
    teachers: [
      { name: "ا.م.د/ اسامه النحاس", img: "images/dr_osama.png", office: "308" },
      { name: "د/ نهال الازلي", img: "images/dr_nehal.png", office: "210" },
      { name: "د/ بسنت طلبة", img: "images/dr_bassant.png", office: "302" }
    ]
  },
  {
    name: "Microprocessor",
    teachers: [
      { name: "ا.م.د/ اسامه النحاس", img: "images/dr_osama.png", office: "308" },
      { name: "د/ هيمن السيد", img: "images/dr_hayman.png", office: "302" },
      { name: "د/ مي محمد", img: "images/dr_mai.png", office: "302" }
    ]
  },
  {
    name: "Java Programming I, II",
    teachers: [
      { name: "د/ محمد عبد الفتاح", img: "images/dr_mohamed_abdelftah.png", office: "320" },
      { name: "م/ محمد عبد الفتاح", img: "images/dr_mohamed_abdelftah.png", office: "320" }
    ]
  },
  {
    name: "Computer Architecture",
    teachers: [
      { name: "د/ رضوى مجدي", img: "images/dr_radwa.png", office: "320" }
    ]
  },
  {
    name: "CCNA R&S II",
    teachers: [
      { name: "د/ ايمان شوقي", img: "images/dr_eman.png", office: "206" }
    ]
  },
  {
    name: "Network Administration",
    teachers: [
      { name: "د/ معتز حسن", img: "images/dr_moataz.png", office: "307" }
    ]
  }
];

const container = document.getElementById("facultyContainer");

subjects.forEach((subj) => {
  const subjectDiv = document.createElement("div");
  subjectDiv.className = "subject";
  subjectDiv.innerHTML = `
    <div class="subject-header">
      <span>${subj.name}</span>
      <i class="fas fa-chevron-down"></i>
    </div>
    <div class="subject-content">
      <div class="teachers">
        ${subj.teachers.map(t => `
          <div class="card">
            <img src="${t.img}" alt="${t.name}">
            <h3>${t.name}</h3>
            <p><strong>المكتب:</strong> ${t.office}</p>
          </div>
        `).join('')}
      </div>
    </div>
  `;
  container.appendChild(subjectDiv);
});

const allSubjects = document.querySelectorAll(".subject");
allSubjects.forEach(sub => {
  sub.querySelector(".subject-header").addEventListener("click", () => {
    allSubjects.forEach(s => {
      if (s !== sub) s.classList.remove("active");
    });
    sub.classList.toggle("active");
  });
});

function goBack() {
  window.location.href = "dashboard.html";
}
</script>''',
    Path(r'd:\vertual 11\staff4.html'): '''<script>
// بيانات المواد والدكاترة للفرقة الرابعة
const subjects = [
  {
    name: "CCNA R&S II",
    teachers: [
      { name: "د/ ايمان شوقي", img: "images/dr_eman.png", office: "206" }
    ]
  },
  {
    name: "Mobile Programming II",
    teachers: [
      { name: "د/ دينا عبد الحفيظ", img: "images/dr_dina.png", office: "307" },
      { name: "م/ فاطمة إبراهيم", img: "images/dr_fatma.png", office: "302" }
    ]
  },
  {
    name: "IoT Architecture",
    teachers: [
      { name: "ا.م.د/ اسامه النحاس", img: "images/dr_osama.png", office: "308" },
      { name: "د/ مي محمد", img: "images/dr_mai.png", office: "302" }
    ]
  },
  {
    name: "Artificial Intelligence",
    teachers: [
      { name: "د/ محمد عبد الفتاح", img: "images/dr_mohamed_abdelftah.png", office: "307" }
    ]
  },
  {
    name: "Windows Programming I",
    teachers: [
      { name: "د/ علي احمد عبد الفتاح", img: "images/dr_ali.png", office: "302" }
    ]
  },
  {
    name: "Signal Processing",
    teachers: [
      { name: "ا.م.د/ اسامه النحاس", img: "images/dr_osama.png", office: "308" },
      { name: "د/ بسنت طلبة", img: "images/dr_bassant.png", office: "302" }
    ]
  },
  {
    name: "CCNA R&S IV",
    teachers: [
      { name: "د/ ايمان شوقي", img: "images/dr_eman.png", office: "206" }
    ]
  },
  {
    name: "CCNA Cyber Security",
    teachers: [
      { name: "د/ علي احمد عبد الفتاح", img: "images/dr_ali.png", office: "302" }
    ]
  },
  {
    name: "Encryption Algorithm",
    teachers: [
      { name: "د/ رضوى مجدي", img: "images/dr_radwa.png", office: "302" }
    ]
  },
  {
    name: "Server Administration",
    teachers: [
      { name: "د/ معتز حسن", img: "images/dr_moataz.png", office: "307" }
    ]
  }
];

const container = document.getElementById("facultyContainer");

subjects.forEach((subj) => {
  const subjectDiv = document.createElement("div");
  subjectDiv.className = "subject";
  subjectDiv.innerHTML = `
    <div class="subject-header">
      <span>${subj.name}</span>
      <i class="fas fa-chevron-down"></i>
    </div>
    <div class="subject-content">
      <div class="teachers">
        ${subj.teachers.map(t => `
          <div class="card">
            <img src="${t.img}" alt="${t.name}">
            <h3>${t.name}</h3>
            <p><strong>المكتب:</strong> ${t.office}</p>
          </div>
        `).join('')}
      </div>
    </div>
  `;
  container.appendChild(subjectDiv);
});

const allSubjects = document.querySelectorAll(".subject");
allSubjects.forEach(sub => {
  sub.querySelector(".subject-header").addEventListener("click", () => {
    allSubjects.forEach(s => {
      if (s !== sub) s.classList.remove("active");
    });
    sub.classList.toggle("active");
  });
});

function goBack() {
  window.location.href = "dashboard.html";
}
</script>'''
}

pattern = re.compile(r"<script>\r\nconst majors = \[.*?function goBack\(\) \{\r\n  window\.location\.href = \"dashboard\.html\";\r\n\}\r\n</script>", re.S)

for path, new_script in updates.items():
    text = path.read_text(encoding='utf-8')
    new_text, count = pattern.subn(new_script, text)
    if count == 0:
        raise RuntimeError(f'No pattern match in {path}')
    path.write_text(new_text, encoding='utf-8')
    print(f'Updated {path}')
