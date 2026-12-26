import React, { useState } from "react";

import "./Register.css";
import Header from "../Header/Header";
import userIcon from "../assets/person.png";
import emailIcon from "../assets/email.png";
import passwordIcon from "../assets/password.png";

const Register = () => {
  const [userName, setUserName] = useState("");
  const [firstName, setFirstName] = useState("");
  const [lastName, setLastName] = useState("");
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");

  const register = async (e) => {
    e.preventDefault();

    const res = await fetch(window.location.origin + "/djangoapp/register", {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({ userName, firstName, lastName, email, password }),
    });

    const json = await res.json();
    if (json.status === "Authenticated") {
      sessionStorage.setItem("username", json.userName);
      window.location.href = window.location.origin;
    } else if (json.error === "Already Registered") {
      alert("The user with same username is already registered");
    } else {
      alert("The user could not be registered.");
    }
  };

  return (
    <div>
      <Header />
      <div className="register_container">
        <div className="header">Sign Up</div>
        <form onSubmit={register}>
          <div className="inputs">
            <div className="input">
              <img src={userIcon} className="img_icon" alt="" />
              <input type="text" name="username" placeholder="Username" aria-label="Username" className="input_field" required onChange={(e) => setUserName(e.target.value)} />
            </div>
            <div className="input">
              <img src={userIcon} className="img_icon" alt="" />
              <input type="text" name="first_name" placeholder="First Name" aria-label="First Name" className="input_field" required onChange={(e) => setFirstName(e.target.value)} />
            </div>
            <div className="input">
              <img src={userIcon} className="img_icon" alt="" />
              <input type="text" name="last_name" placeholder="Last Name" aria-label="Last Name" className="input_field" required onChange={(e) => setLastName(e.target.value)} />
            </div>
            <div className="input">
              <img src={emailIcon} className="img_icon" alt="" />
              <input type="email" name="email" placeholder="Email" aria-label="Email" className="input_field" required onChange={(e) => setEmail(e.target.value)} />
            </div>
            <div className="input">
              <img src={passwordIcon} className="img_icon" alt="" />
              <input type="password" name="psw" placeholder="Password" aria-label="Password" className="input_field" required onChange={(e) => setPassword(e.target.value)} />
            </div>
          </div>
          <div className="submit_panel">
            <input className="submit" type="submit" value="Register" />
          </div>
        </form>
      </div>
    </div>
  );
};

export default Register;
