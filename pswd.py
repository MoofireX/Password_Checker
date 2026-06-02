import math
import string
import kagglehub
import pandas as pd

class pswd():
  def __init__(self, path):
    self.path = path
    self.special_chars = [
    "!", "@", "#", "$", "%", "^", "&", "*", "(", ")",
    "-", "_", "=", "+", "[", "]", "{", "}", "\\", "|",
    ";", ":", "'", "\"", ",", ".", "<", ">", "/", "?",
    "`", "~"
    ]

  def read_csv(self):
    dataset = pd.read_csv(self.path+"/passwords.csv")
    return dataset

  def setup(self):
    dataset = self.read_csv()
    self.common_pswds = dataset["password"].astype(str).unique()

  def get_pswd(self):
    pswd = input("Enter password(s): ")
    return pswd.split()

  def get_len(self, password):
    return len(password)

  def check_upper(self, password):
    for char in password:
      if char.isupper():
        return True
    return False

  def check_lower(self, password):
    for char in password:
      if char.islower():
        return True
    return False

  def check_special(self, password):
    for char in password:
      if char in self.special_chars:
        return True
    return False

  def check_entropy(self, password):
    self.pool = 0

    if any(c.islower() for c in password):
        self.pool += 26
    if any(c.isupper() for c in password):
        self.pool += 26
    if any(c.isdigit() for c in password):
        self.pool += 10
    if any(c in string.punctuation for c in password):
        self.pool += len(string.punctuation)

    if self.pool == 0:
        return 0

    entropy = len(password) * math.log2(self.pool)
    return entropy

  def check_strength(self, password):
    if self.get_len(str(password)) < 8:
      return False
    elif self.check_upper(str(password)) == False:
      return False
    elif self.check_lower(str(password)) == False:
      return False
    elif self.check_special(str(password)) == False:
      return False
    else:
      return True

  def check_common(self, password):
    if password in self.common_pswds:
      return True
    else:
      return False

  def check_pswd(self):
    pswd = self.get_pswd()
    if len(pswd) == 0:
      raise ValueError("Password cannot be empty")
      exit()


  def format_data(self, password):
    upper = []
    lower = []
    special = []
    strength = []
    common = []
    entropy = []
    upper.append(self.check_upper(password[0]))
    lower.append(self.check_lower(password[0]))
    special.append(self.check_special(password[0]))
    strength.append(self.check_strength(password[0]))
    common.append(self.check_common(str(password[0])))
    entropy.append(self.check_entropy(password[0]))

    if len(password) == 2:
      upper.append(self.check_upper(password[1]))
      lower.append(self.check_lower(password[1]))
      special.append(self.check_special(password[1]))
      strength.append(self.check_strength(password[1]))
      common.append(self.check_common(str(password[1])))
      entropy.append(self.check_entropy(password[1]))

    return upper, lower, special, strength, common, entropy

  def compare(self, password, upper, lower, special, strength, common, entropy):
    data = {"Password" : [password[0], password[1]], "Upper" : [upper[0], upper[1]], "Lower" : [lower[0], lower[1]], "Special" : [special[0], special[1]], "Strong" : [strength[0], strength[1]], "Common" : [common[0], common[1]], "Entropy": [entropy[0], entropy[1]]}
    df = pd.DataFrame(data)
    return df

  def main(self):
    self.setup()
    password = self.get_pswd()
    upper = [0, 0]
    lower = [0, 0]
    special = [0, 0]
    strength = [0, 0]
    common = [0, 0]
    upper, lower, special, strength, common, entropy = self.format_data(password)
    if len(password) < 2:
      print(f"Password: {str(password)}")
      print(f"Upper Case Letters: {upper[0]}")
      print(f"Lower Case Letters: {lower[0]}")
      print(f"Special Characters: {special[0]}")
      print(f"Strong: {strength[0]}")
      print(f"Common: {common[0]}")
      print(f"Entropy: {entropy[0]}")
    else:
      df = self.compare(password, upper, lower, special, strength, common, entropy)
      print(df.head())
if __name__ == "__main__":
  path = kagglehub.dataset_download("utkarshx27/passwords")
  pswd_checker = pswd(path)
  pswd_checker.check_pswd()
  pswd_checker.main()
