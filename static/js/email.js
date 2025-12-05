const nodemailer = require("nodemailer");

async function sendFakeEmail(to, subject, message) {
  // Fake SMTP transporter
  const transporter = nodemailer.createTransport({
    streamTransport: true, // ما بيرسل فعليًا
    newline: "unix",
    buffer: true,
  });

  const mailOptions = {
    from: "clinic@example.com",
    to: to,
    subject: subject,
    text: message,
  };

  const info = await transporter.sendMail(mailOptions);

  console.log("=== Fake Email Sent ===");
  console.log("To:", to);
  console.log("Subject:", subject);
  console.log("Message:", message);
  console.log("Raw Content:\n", info.message.toString());
}

module.exports = sendFakeEmail;
