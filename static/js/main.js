const doctor = document.querySelector(".doctor");
const infoDoctor = document.querySelectorAll(".infoDoctor");
const doctorsSection = document.getElementById("doctors");
const loginBtn = document.querySelector(".loginBtn");
const doctorBtn = document.querySelector("#doctor-btn");
const patientBtn = document.querySelector("#patient-btn");
const homeBtn = document.querySelector(".home");
const btnPulse = document.querySelector(".btn.pulse");
const btnPulse1 = document.querySelector(".btn.pulse1");
const newAccount = document.querySelector(".newAccount");
const btn1 = document.querySelector(".btn1");

/*اخفاء كل من واجهة حجز الموعد وواجهة اجراء التحليل عند الضغط على  ×*/
document.querySelectorAll(".close-modal1").forEach((btn) => {
  btn.addEventListener("click", () => {
    // إخفاء جميع المودالات
    document.querySelectorAll(".modal, .modal1").forEach((modal) => {
      modal.style.display = "none";
    });
  });
});

/*doctors*/
doctor.addEventListener("click", () => {
  localStorage.setItem("goDoctor", "1");
  window.location.href = "/";
});

if (doctorsSection && localStorage.getItem("goDoctor") === "1") {
  doctorsSection.scrollIntoView({ behavior: "smooth" });
  infoDoctor.forEach((doctor) => (doctor.style.display = "block"));
  localStorage.removeItem("goDoctor");
}

/* login patient (nav)*/
loginBtn.addEventListener("click", function () {
  window.location.href = "/login/patient";
});

/* login doctor */
if (doctorBtn && patientBtn) {
  doctorBtn.addEventListener("click", function () {
    doctorBtn.classList.add("active");
    patientBtn.classList.remove("active");
    window.location.href = "/login/doctor";
  });
}

/* login patient */
if (doctorBtn && patientBtn) {
  patientBtn.addEventListener("click", function () {
    patientBtn.classList.add("active");
    doctorBtn.classList.remove("active");
    window.location.href = "/login/patient";
  });
}

/* home */
homeBtn.addEventListener("click", function () {
  window.location.href = "/";
});

/* doctor page */
if (btnPulse)
  btnPulse.addEventListener("click", function () {
    window.location.href = "/doctor";
  });

/* patient page */
if (btnPulse1)
  btnPulse1.addEventListener("click", function () {
    window.location.href = "/patient";
  });

/* signup */
if (newAccount)
  newAccount.addEventListener("click", function () {
    window.location.href = "/signup";
  });

/*التنقل بين اعمال الطبيب  */
document.addEventListener("DOMContentLoaded", () => {
  // الأزرار/Divs
  const PatientBtn = document.getElementById("patient_btn");
  const SearchBtn = document.getElementById("Search_btn");
  const AddBtn = document.getElementById("add-patient");
  const AppointmentBtn = document.getElementById("appointment_btn");

  const buttons = [PatientBtn, SearchBtn, AddBtn, AppointmentBtn];

  // الأقسام
  const PatientsSection = document.getElementById("patients");
  const SearchSection = document.getElementById("search");
  const AddPatientSection = document.getElementById("AddPatientSection");
  const AppsSection = document.querySelector(".apps");

  const allSections = [
    PatientsSection,
    SearchSection,
    AddPatientSection,
    AppsSection,
  ].filter(Boolean);

  function showSection(sectionToShow, activeBtn) {
    // إظهار القسم المناسب وإخفاء الباقي
    allSections.forEach((sec) => {
      sec.style.display = sec === sectionToShow ? "block" : "none";
    });

    // تفعيل الزر المناسب وإلغاء تفعيل الباقي
    buttons.forEach((btn) => {
      if (btn) btn.classList.toggle("active", btn === activeBtn);
    });
  }

  // ربط الأحداث
  if (PatientBtn)
    PatientBtn.addEventListener("click", () =>
      showSection(PatientsSection, PatientBtn)
    );
  if (SearchBtn)
    SearchBtn.addEventListener("click", () =>
      showSection(SearchSection, SearchBtn)
    );
  if (AddBtn)
    AddBtn.addEventListener("click", () =>
      showSection(AddPatientSection, AddBtn)
    );
  if (AppointmentBtn)
    AppointmentBtn.addEventListener("click", () =>
      showSection(AppsSection, AppointmentBtn)
    );

  // إخفاء جميع الأقسام عند التحميل
  allSections.forEach((sec) => (sec.style.display = "none"));
  if (PatientsSection) showSection(PatientsSection, PatientBtn); // افتراضياً الزر الأول مفعل
});

/*الغاء الطبيب لموعد مريض */
document.querySelectorAll(".cancel-btn").forEach((btn) => {
  btn.addEventListener("click", function () {
    const appointmentItem = this.closest(".appointment-item");
    if (confirm("Are you sure you want to cancel this appointment?")) {
      appointmentItem.style.opacity = "0.5";
      setTimeout(() => {
        appointmentItem.remove();
        // Here you can add code to send cancellation request to server
      }, 500);
    }
  });
});

/*حذف مريض*/
document.querySelectorAll(".delete-patient").forEach((btn) => {
  btn.addEventListener("click", function () {
    if (confirm("Are you sure you want to delete this patient record?")) {
      const row = this.closest("tr");
      row.style.opacity = "0.5";
      setTimeout(() => {
        row.remove();
        // Here you can add code to send delete request to server
      }, 500);
    }
  });
});

/*تعديل مريض*/
document.querySelectorAll(".edit-patient").forEach((btn) => {
  btn.addEventListener("click", function () {
    const row = this.closest("tr");

    const cells = row.querySelectorAll("td");

    // Here you can open an edit form with current patient data
    alert("Edit form will open for patient: " + cells[0].textContent);
    // In a real application, you would populate the form with current patient data
  });
});

/*البحث عن مريض*/
const searchBtn = document.getElementById("searchBtn");
if (searchBtn)
  searchBtn.addEventListener("click", function () {
    const searchTerm = document.getElementById("searchPatient").value.trim();
    const resultsDiv = document.getElementById("searchResults");

    if (searchTerm === "") {
      resultsDiv.innerHTML =
        '<div class="alert alert-error">Please enter a search term</div>';
      return;
    }

    // إعادة إرفاق معالجات الأحداث لأزرار الإلغاء الجديدة
    document
      .querySelectorAll("#appointmentsList .cancel-btn")
      .forEach((btn) => {
        btn.addEventListener("click", function () {
          const appointmentItem = this.closest(".appointment-item");
          if (confirm("هل أنت متأكد من إلغاء هذا الموعد؟")) {
            appointmentItem.style.opacity = "0.5";
            setTimeout(() => {
              appointmentItem.remove();
            }, 500);
          }
        });
      });
  });

/************************************************************************************************************************ */
const allTabs = document.querySelectorAll(".nav-links1 a, .sidebar-menu1 a");
const appointmentModal = document.getElementById("appointment-modal");
const labResultModal = document.getElementById("lab-result-modal");

allTabs.forEach((tab) => {
  tab.addEventListener("click", (e) => {
    e.preventDefault();

    const sectionId = tab.dataset.section;

    // إذا الزر هو Book New Appointment
    if (sectionId === "appointment-modal") {
      appointmentModal.style.display = "flex"; // أو block حسب CSS
      return; // نوقف باقي الكود لأن المودال مستقل
    }

    // إذا الزر هو Book New Appointment
    if (sectionId === "lab-result-modal") {
      labResultModal.style.display = "flex"; // أو block حسب CSS
      return; // نوقف باقي الكود لأن المودال مستقل
    }

    // إزالة التفعيل من كل الأزرار
    allTabs.forEach((t) => t.classList.remove("active1"));

    // تفعيل الزر الحالي والزر المطابق له من القائمة الثانية
    allTabs.forEach((t) => {
      if (t.dataset.section === sectionId) {
        t.classList.add("active1");
      }
    });

    // إخفاء جميع الأقسام
    document.querySelectorAll(".content-section1").forEach((c) => {
      c.classList.add("hidden1");
    });

    // إظهار القسم المطلوب
    const targetSection = document.getElementById(sectionId);
    if (targetSection) {
      targetSection.classList.remove("hidden1");
    }
  });
});

document.addEventListener("DOMContentLoaded", () => {
  // جلب قيمة النتيجة من الباك
  const labResultValue = "{{ lab_result|default('') }}";

  if (labResultValue) {
    // 1) أخفي كل الأقسام
    document
      .querySelectorAll(".content-section1")
      .forEach((sec) => sec.classList.add("hidden1"));

    // 2) أظهر قسم Lab Results
    const labResultsSection = document.getElementById("lab-results");
    if (labResultsSection) labResultsSection.classList.remove("hidden1");

    // 3) إزالة التفعيل من كل التابات
    document
      .querySelectorAll(".nav-links1 a, .sidebar-menu1 a")
      .forEach((t) => t.classList.remove("active1"));

    // 4) تفعيل تاب Lab Results
    document
      .querySelectorAll(".nav-links1 a, .sidebar-menu1 a")
      .forEach((t) => {
        if (t.dataset.section === "lab-results") t.classList.add("active1");
      });

    // Scroll لأعلى الصفحة (اختياري)
    window.scrollTo({ top: 0, behavior: "smooth" });
  }
});

/* تعديل السجل الطبي*/
const editMedicalRecordBtn = document.getElementById("edit-medical-record1");
if (editMedicalRecordBtn)
  editMedicalRecordBtn.addEventListener("click", function () {
    alert("Medical record edit form will open");
  });

/*تعديل البيانات الشخصية*/
const editPersonalDataBtn = document.getElementById("edit-personal-data1");
if (editPersonalDataBtn)
  editPersonalDataBtn.addEventListener("click", function () {
    alert("Personal data edit form will open");
  });

/*الغاء المريض لموعده*/
const cancelAppointmentBtns = document.querySelectorAll(".btn-danger1");
if (cancelAppointmentBtns)
  cancelAppointmentBtns.forEach((btn) => {
    btn.addEventListener("click", function () {
      if (confirm("Are you sure you want to cancel this appointment?")) {
        alert("Appointment cancelled successfully");
      }
    });
  });
/********************** */ document.addEventListener("DOMContentLoaded", () => {
  const statusDiv = document.querySelector("#signup-status");
  if (!statusDiv) return;

  const successMsg = document.querySelector("#patient-success");
  const errDiv = document.querySelector("#patient-error");
  const errText = document.querySelector("#patient-error-text");

  // رسالة النجاح
  if (statusDiv.dataset.success === "True" && successMsg) {
    successMsg.style.display = "block";
    setTimeout(() => (successMsg.style.display = "none"), 7000);
  }

  // رسالة الخطأ
  if (
    statusDiv.dataset.error &&
    errDiv &&
    errText &&
    statusDiv.dataset.error.trim() !== ""
  ) {
    errText.innerText = statusDiv.dataset.error;
    errDiv.style.display = "block";
    setTimeout(() => (errDiv.style.display = "none"), 7000);
  }
});

const alertBox = document.getElementById("alert-message");

if (alertBox) {
  // تشغيل الأنيميشن
  setTimeout(() => {
    alertBox.classList.add("alert-show");
  }, 100);

  // إخفاء الألرت بعد 3 ثواني
  setTimeout(() => {
    alertBox.classList.remove("alert-show");
    setTimeout(() => {
      alertBox.remove();
    }, 400);
  }, 3000);
}

setTimeout(function () {
  var alertDiv = document.getElementById("urgent-alert");
  if (alertDiv) {
    alertDiv.style.display = "none";
  }
}, 10000);
