const express = require('express');
const nodemailer = require('nodemailer');
const cors = require('cors');

const app = express();
app.use(cors());
app.use(express.json());

app.post('/report', async (req, res) => {
  const { url } = req.body;

  const transporter = nodemailer.createTransport({
    service: 'gmail',
    auth: {
      user: 'biswassudipto654@gmail.com',
      pass: 'sudiptobiswas1234567890'
    }
  });

  const mailOptions = {
    from: 'biswassudipto654@gmail.com',
    to: 'presidencyuniversity@gmail.com',
    subject: 'Phishing URL Reported',
    text: The following URL was reported as unsafe:\n\n${url}
  };

  try {
    await transporter.sendMail(mailOptions);
    res.status(200).send("Reported");
  } catch (error) {
    console.error(error);
    res.status(500).send("Email failed");
  }
});

app.listen(3000, () => {
  console.log("Server listening on port 3000");
});