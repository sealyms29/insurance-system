import sys
import getpass
from datetime import datetime

#***************
#Class Authentication
#Implemented by Cyndelyn Devung Elisa (97337)
#****************************/
class Authentication:
    def __init__(self):
        self.users = {}  # Format: {username: {"password": password, "role": role}}

    def login(self, username, password):
        if username in self.users and self.users[username]["password"] == password:
            print(f"Login successful! Role: {self.users[username]['role']}")
            return self.users[username]["role"]
        else:
            print("Login failed! Please check your username and password.")
            return None

    def register(self, username, password, role):
        if username in self.users:
            print(f"Username {username} is already taken. Please choose another one.")
        else:
            self.users[username] = {"password": password, "role": role}
            print(f"Account created for {username} with role {role}.")

#***************
#Class PolicyManagement
#Implemented by Mishellyiana Su (97519)
#****************************/

class PolicyManagement:
    def __init__(self):
        self.policies = []
        self.policy_id_counter = 1
        self.preset_policies = [
            {"Policy ID": 1, "Policy Name": "Health Insurance", "Policy Type": "Health", "Premium Amount": 100, "Coverage Details": "Covers general medical expenses, doctor visits, and surgeries."},
            {"Policy ID": 2, "Policy Name": "Life Insurance", "Policy Type": "Life", "Premium Amount": 150, "Coverage Details": "Provides coverage for beneficiaries in case of the policyholder's death."},
            {"Policy ID": 3, "Policy Name": "Vehicle Insurance", "Policy Type": "Vehicle", "Premium Amount": 200, "Coverage Details": "Covers damages to your car and third-party liability."},
            {"Policy ID": 4, "Policy Name": "Home Insurance", "Policy Type": "Home", "Premium Amount": 120, "Coverage Details": "Covers damages to your home from natural disasters, fire, and theft."},
            {"Policy ID": 5, "Policy Name": "Travel Insurance", "Policy Type": "Travel", "Premium Amount": 50, "Coverage Details": "Covers medical expenses and trip cancellations during travel."},
            {"Policy ID": 6, "Policy Name": "Pet Insurance", "Policy Type": "Pet", "Premium Amount": 80, "Coverage Details": "Covers veterinary expenses for your pets."}
        ]
        
        # Adding a default policy with "Expired" status, automatically assigned to user
        self.default_policy = {
            "Policy ID": 99, 
            "Policy Name": "Default Health Insurance", 
            "Policy Type": "Health", 
            "Premium Amount": 100, 
            "Coverage Details": "Covers general medical expenses.", 
            "Status": "Expired"
        }
        self.policies.append(self.default_policy)  # Automatically add this policy to user's policies

    def submit_policy(self):
        print("Please select a policy to subscribe to:")
        for policy in self.preset_policies:
            print(f"{policy['Policy ID']}. {policy['Policy Name']}")

        policy_choice = int(input("Enter the Policy ID to select a policy: "))
        selected_policy = None
        for policy in self.preset_policies:
            if policy["Policy ID"] == policy_choice:
                selected_policy = policy
                break
    
        if selected_policy:
            policy_exists = any(existing_policy["Policy Type"] == selected_policy["Policy Type"] for existing_policy in self.policies)
        
            if policy_exists:
                print(f"You already have a {selected_policy['Policy Type']} policy.")
            else:
                selected_policy["Status"] = "Pending Approval"
                self.policies.append(selected_policy)
                print(f"Your subscription to {selected_policy['Policy Name']} is pending approval.")
        else:
            print("Invalid Policy ID. Subscription failed.")

    def view_policies(self): 
        if not self.policies and not self.policies: 
            print("No policies have been submitted yet.") 
        else: 
            print("Here are the available policies:") 
            headers = ["Policy ID", "Policy Name", "Policy Type", "Premium Amount", "Coverage Details", "Status"] 
            
            # Print headers with proper formatting 
            print(f"{headers[0]:<12} {headers[1]:<20} {headers[2]:<15} {headers[3]:<15} {headers[4]:<30} {headers[5]:<10}") 
            print("-" * 150) # Line separator 

            # Print preset policies 
            for policy in self.preset_policies: 
                print(f"{policy['Policy ID']:<12} {policy['Policy Name']:<20} {policy['Policy Type']:<15} {policy['Premium Amount']:<15} {policy['Coverage Details']:<30} Available") 
            print()
            print("Here are the selected policies:") 
            headers = ["Policy ID", "Policy Name", "Policy Type", "Premium Amount", "Coverage Details", "Status"] 
            
            # Print headers with proper formatting 
            print(f"{headers[0]:<12} {headers[1]:<20} {headers[2]:<15} {headers[3]:<15} {headers[4]:<30} {headers[5]:<10}") 
            print("-" * 150) # Line separator 
            
            # Print user policies 
            for policy in self.policies: 
                print(f"{policy['Policy ID']:<12} {policy['Policy Name']:<20} {policy['Policy Type']:<15} {policy['Premium Amount']:<15} {policy['Coverage Details']:<30} {policy['Status']:<10}")


    def approve_policy(self):
        policy_id_to_approve = int(input("Enter Policy ID to approve: "))
        policy_found = False
        for policy in self.policies: 
            if policy["Policy ID"] == policy_id_to_approve: 
                if policy["Status"] == "Pending Approval": 
                    policy["Status"] = "Active" 
                    print(f"Policy with Policy ID {policy_id_to_approve} has been approved and is now Active.")
                else: 
                    print("This policy is not pending approval.") 
                policy_found = True 
                break 
            if not policy_found: 
                print("Policy ID not found. Approval failed.")
    
    def reject_policy(self): 
        policy_id_to_reject = int(input("Enter Policy ID to reject: ")) 
        policy_found = False 
        for policy in self.policies: 
            if policy["Policy ID"] == policy_id_to_reject: 
                if policy["Status"] == "Pending Approval": 
                    policy["Status"] = "Rejected" 
                    print(f"Policy with Policy ID {policy_id_to_reject} has been rejected.") 
                else: print("This policy is not pending approval.") 
                policy_found = True 
                break 
            if not policy_found: 
                print("Policy ID not found. Rejection failed.")


    def cancel_policy(self):
        policy_id_to_cancel = int(input("Enter Policy ID to cancel: "))
        policy_found = False
        for policy in self.policies:
            if policy["Policy ID"] == policy_id_to_cancel:
                policy["Status"] = "Canceled"
                policy_found = True
                print(f"Policy with Policy ID {policy_id_to_cancel} has been canceled.")
                break
        if not policy_found:
            print("Policy ID not found. Cancellation failed.")

    def renew_policy(self):
        policy_id_to_renew = int(input("Enter Policy ID to renew: "))
        policy_found = False
        for policy in self.policies:
            if policy["Policy ID"] == policy_id_to_renew:
                if policy["Status"] == "Expired" or policy["Status"] == "Canceled":
                    policy["Status"] = "Active"
                    print(f"Policy with Policy ID {policy_id_to_renew} has been renewed and is now Active.")
                else:
                    print("This policy is already active. Renewal not required.")
                policy_found = True
                break
        if not policy_found:
            print("Policy ID not found. Renewal failed.")

    def cancel_renewal(self):
        policy_id_to_cancel_renewal = int(input("Enter Policy ID to cancel renewal: "))
        policy_found = False
        for policy in self.policies:
            if policy["Policy ID"] == policy_id_to_cancel_renewal:
                if policy["Status"] == "Active":
                    policy["Status"] = "Canceled"
                    print(f"Renewal for Policy ID {policy_id_to_cancel_renewal} has been canceled.")
                else:
                    print("This policy is already canceled. No renewal to cancel.")
                policy_found = True
                break
        if not policy_found:
            print("Policy ID not found. Cancel renewal failed.")

    def create_policy(self):
        print("Create a new policy:")
        policy_name = input("Enter Policy Name: ")
        policy_type = input("Enter Policy Type: ")
        try:
            premium_amount = float(input("Enter Premium Amount: "))
        except ValueError:
            print("Invalid premium amount. Policy creation aborted.")
            return
        coverage_details = input("Enter Coverage Details: ")

        policy = {
            "Policy ID": self.policy_id_counter,
            "Policy Name": policy_name,
            "Policy Type": policy_type,
            "Premium Amount": premium_amount,
            "Coverage Details": coverage_details,
            "Status": "Available",
            "CreatedByAgent": True  # Marking this policy as created by an agent
        }
        self.policies.append(policy)
        self.policy_id_counter += 1
        print(f"Policy '{policy_name}' created successfully!")

    def update_policy(self):
        policy_id_to_update = int(input("Enter Policy ID to update: "))
        policy_found = False
        for policy in self.policies:
            if policy["Policy ID"] == policy_id_to_update:
                policy_found = True
                policy_name = input("Enter new Policy Name: ")
                policy_type = input("Enter new Policy Type: ")
                try:
                    premium_amount = float(input("Enter new Premium Amount: "))
                except ValueError:
                    print("Invalid premium amount. Policy update aborted.")
                    return
                coverage_details = input("Enter new Coverage Details: ")

                policy.update({
                    "Policy Name": policy_name,
                    "Policy Type": policy_type,
                    "Premium Amount": premium_amount,
                    "Coverage Details": coverage_details
                })
                print(f"Policy with Policy ID {policy_id_to_update} has been updated.")
                break
        if not policy_found:
            print("Policy ID not found. Update failed.")

   
1
#***************
#Class RiskManagement
#Implemented by Nur Ainainihanan Binti Rozman (97650)
#****************************/

class RiskManagement:
    def __init__(self):
        self.risks = []
        self.risk_id_counter = 1

    def write_risk(self):
        risk_name = input("Enter the risk name: ")
        risk_description = input("Enter a brief description of the risk: ")
        risk_type = input("Enter the type of risk (e.g., Fire, Flood, Theft): ")
        risk_value = float(input("Enter the risk value: "))

        new_risk = {
            "Risk ID": self.risk_id_counter,
            "Risk Name": risk_name,
            "Description": risk_description,
            "Risk Type": risk_type,
            "Risk Value": risk_value,
            "Risk Status": "Pending"
        }
        self.risks.append(new_risk)
        self.risk_id_counter += 1
        print(f"Risk '{risk_name}' has been written successfully.")

    def evaluate_risk(self):
        risk_id_to_evaluate = int(input("Enter the Risk ID to evaluate: "))
        risk_found = False
        for risk in self.risks:
            if risk["Risk ID"] == risk_id_to_evaluate:
                print("Evaluating risk...")
                evaluation = input("Enter the evaluation outcome (e.g., Accept, Reject): ")
                risk["Risk Status"] = evaluation
                risk_found = True
                print(f"Risk with Risk ID {risk_id_to_evaluate} has been evaluated as {evaluation}.")
                break
        if not risk_found:
            print("Risk ID not found. Evaluation failed.")

    def delete_risk(self):
        risk_id_to_delete = int(input("Enter the Risk ID to delete: "))
        risk_found = False
        for risk in self.risks:
            if risk["Risk ID"] == risk_id_to_delete:
                self.risks.remove(risk)
                risk_found = True
                print(f"Risk with Risk ID {risk_id_to_delete} has been deleted.")
                break
        if not risk_found:
            print("Risk ID not found. Deletion failed.")

    def view_risks(self):
        if not self.risks:
            print("No risks have been written yet.")
        else:
            print("Here are the written risks:")
            headers = ["Risk ID", "Risk Name", "Description", "Risk Type", "Risk Value", "Risk Status"]

            # Print headers with proper formatting
            print(f"{headers[0]:<12} {headers[1]:<20} {headers[2]:<30} {headers[3]:<15} {headers[4]:<15} {headers[5]:<10}")
            print("-" * 100)  # Line separator

            # Print risk data
            for risk in self.risks:
                print(f"{risk['Risk ID']:<12} {risk['Risk Name']:<20} {risk['Description']:<30} {risk['Risk Type']:<15} {risk['Risk Value']:<15} {risk['Risk Status']:<10}")


    def update_risk(self):
        risk_id_to_update = int(input("Enter Risk ID to update: "))
        risk_found = False
        for risk in self.risks:
            if risk["Risk ID"] == risk_id_to_update:
                risk_found = True
                risk_type = input("Enter new Risk Type: ")
                description = input("Enter new Description of Risk: ")

                risk.update({
                    "Risk Type": risk_type,
                    "Description": description
                })
                print(f"Risk with Risk ID {risk_id_to_update} has been updated.")
                break

        if not risk_found:
            print("Risk ID not found. Update failed.")


#/***************
#Class InsuranceSystem
#Implemented by Mishellyiana Su (97519)
#****************************/

class InsuranceSystem:
    def __init__(self):
        self.auth = Authentication()
        self.claim_management = ClaimManagement()
        self.policy_management = PolicyManagement()      
        self.risk_management = RiskManagement()

#/***************
#Main Menu
#Implemented by Nur Ainainihanan Binti Rozman (97650)
#****************************/

    def display_main_menu(self):
        while True:
            print("---------------------------------")
            print("| Welcome to the Insurance System |")
            print("---------------------------------")
            print("1. Login")
            print("2. Register")
            print("3. Quit")
            option = input("Select an option: ")

            if option == "1":
                self.display_login()
            elif option == "2":
                self.display_register()
            elif option == "3":
                print("Thank you for using the Insurance System. Goodbye!")
                exit()
            else:
                print("Invalid option. Please try again.")

    # SIMULATED CR-02: use input() when getpass is not supported
    def read_password(self, prompt):
        if sys.stdin.isatty():
            return getpass.getpass(prompt)
        return input(prompt)

    def display_login(self):
        username = input("Enter username: ")
        password = self.read_password("Enter password: ")
        role = self.auth.login(username, password)
        if role:
            self.display_main_system_menu(role, username)  # SIMULATED CR-03: pass username

    def display_register(self):
        username = input("Enter username: ")
        password = self.read_password("Enter password: ")
    
        print("Select role:")
        roles = ["Customer", "Admin", "Agent", "Underwriter", "Claim Adjuster"]
        for i, role in enumerate(roles, 1):
            print(f"{i}. {role}")
    
        try:
            role_choice = int(input("Enter the number corresponding to your role: "))
            if 1 <= role_choice <= len(roles):
                role = roles[role_choice - 1]
                self.auth.register(username, password, role)
            else:
                print("Invalid choice. Registration failed.")
        except ValueError:
            print("Invalid input. Please enter a number.")
        # SIMULATED CR-01: Reword registration prompt to "Press Enter"
        input("Press Enter to return to the main menu...")

    def display_main_system_menu(self, role, username=None):
        while True:
            print("---------------------------------")
            print("| Insurance System Main Menu     |")
            print("---------------------------------")
            if role == "Customer":
                print("1. Claim Management")
                print("2. Policy Management")
                print("3. Make Payment")
            elif role == "Claim Adjuster":
                print("1. View Claims")
                print("2. Reject a Claim")
                print("3. Approve a Claim")
            elif role == "Underwriter":  # Underwriter Menu
                print("1. Write Risk")
                print("2. Evaluate Risk")
                print("3. Delete Risk")
                print("4. View Risks")
            elif role == "Admin" :
                print("1. Update Policy")
                print("2. Update Claim")
                print("3. Update Risk")
                print("4. View Policies")
                print("5. View Claim")
                print("6. View Risk")
            elif role == "Agent" :
                print("1. Approve Policy")
                print("2. Reject Policy")
                print("3. View Policies")
            print("0. Logout")
            option = input("Select an option: ")

            if option == "1" and role == "Customer":
                self.display_claim_management(username)
            elif option == "2" and role == "Customer":
                self.display_policy_management()
            elif option == "3" and role == "Customer":
                self.make_payment()
            elif option == "1" and role == "Claim Adjuster":
                self.claim_management.view_claims(role="Claim Adjuster")
            elif option == "2" and role == "Claim Adjuster":
                self.claim_management.reject_claim() 
            elif option == "3" and role == "Claim Adjuster":
                self.claim_management.approve_claim()
            elif option == "1" and role == "Underwriter":  # Underwriter Menu Logic
                self.risk_management.write_risk()
            elif option == "2" and role == "Underwriter":
                self.risk_management.evaluate_risk()
            elif option == "3" and role == "Underwriter":
                self.risk_management.delete_risk()
            elif option == "4" and role == "Underwriter":
                self.risk_management.view_risks()
            elif option == "1" and role == "Admin":
                self.policy_management.update_policy() 
            elif option == "2" and role == "Admin":
                self.claim_management.update_claim()
            elif option == "3" and role == "Admin":
                self.risk_management.update_risk()
            elif option == "4" and role == "Admin":
                self.policy_management.view_policies() 
            elif option == "5" and role == "Admin":
                self.claim_management.view_claims()
            elif option == "6" and role == "Admin":
                self.risk_management.view_risks()
            elif option == "1" and role == "Agent":
                self.policy_management.approve_policy() 
            elif option == "2" and role == "Agent":
                self.policy_management.reject_policy()
            elif option == "3" and role == "Agent":
                self.policy_management.view_policies()
            elif option == "0":
                print("Logged out. Returning to main menu...")
                break
            else:
                print("Invalid option or access denied. Please try again.")
                
    def display_claim_adjuster_menu(self):
        while True:
            print("---------------------------------")
            print("| Claim Adjuster Menu            |")
            print("---------------------------------")
            print("1. View Claims")
            print("2. Approve a Claim")
            print("3. Delete a Claim")
            print("4. Back to Main Menu")
            option = input("Select an option: ")
            
            if option == "1":
                self.claim_management.view_claims()
            elif option == "2":
                self.claim_management.approve_claim()
            elif option == "3":
                self.claim_management.delete_claim()
            elif option == "4":
                break
            else:
                print("Invalid option. Please try again.")

    def display_claim_management(self, username=None):
        while True:
            print("---------------------------------")
            print("| Claim Management Menu         |")
            print("---------------------------------")
            print("1. File a Claim")
            print("2. View Claims")
            print("3. Delete a Claim")
            print("4. Back to Main Menu")
            option = input("Select an option: ")
            if option == "1":
                self.claim_management.file_claim(username)
            elif option == "2":
                self.claim_management.view_claims(username=username)
            elif option == "3":
                self.claim_management.delete_claim()
            elif option == "4":
                break
            else:
                print("Invalid option. Please try again.")

    def display_policy_management(self):
        while True:
            print("---------------------------------")
            print("| Policy Management Menu        |")
            print("---------------------------------")
            print("1. Submit Policy")
            print("2. View Policies")
            print("3. Cancel Policy")
            print("4. Renew Policy")
            print("5. Cancel Renewal")
            print("6. Back to Main Menu")
            option = input("Select an option: ")
            if option == "1":
                self.policy_management.submit_policy()
            elif option == "2":
                self.policy_management.view_policies()
            elif option == "3":
                self.policy_management.cancel_policy()
            elif option == "4":
                self.policy_management.renew_policy()
            elif option == "5":
                self.policy_management.cancel_renewal()
            elif option == "6":
                break
            else:
                print("Invalid option. Please try again.")

    def make_payment(self):
        print("Select a policy to make a payment:")
        # Display active policies to the user
        active_policies = [policy for policy in self.policy_management.policies if policy["Status"] == "Active"]
        if not active_policies:
            print("You have no active policies. Payment cannot be made.")
            return

        for policy in active_policies:
            print(f"{policy['Policy ID']}. {policy['Policy Name']} - Monthly Premium: {policy['Premium Amount']}")

        policy_choice = int(input("Enter the Policy ID to select a policy: "))
        selected_policy = None
        for policy in active_policies:
            if policy["Policy ID"] == policy_choice:
                selected_policy = policy
                break

        if selected_policy:
            # Confirm payment details
            print(f"\nYou selected: {selected_policy['Policy Name']}")
            print(f"Premium amount: {selected_policy['Premium Amount']}")
            confirmation = input("Do you want to proceed with the payment? (yes/no): ").lower()
        
            if confirmation == "yes":
                months_left = self.calculate_payment_duration(selected_policy["Premium Amount"])
                total_balance = selected_policy["Premium Amount"] * months_left
                print(f"Payment successful! You paid: {selected_policy['Premium Amount']}")
                print(f"Balance left: {total_balance - selected_policy['Premium Amount']}")
                print(f"Months remaining to fully pay: {months_left - 1}")
            elif confirmation == "no":
                print("Payment cancelled.")
            else:
                print("Invalid response. Payment not processed.")
        else:
            print("Invalid Policy ID selected.")

    def calculate_payment_duration(self, premium_amount):
        # This function assumes a default of monthly premium payments
        # Here we assume the total coverage cost is for one year (12 months)
        # You can change this logic based on your exact requirements
        yearly_cost = premium_amount * 12  # Assuming 12 months in a year
        print(f"Yearly premium amount is: {yearly_cost}")
        return 12  # Returning 12 months for a typical yearly plan

    def display_admin_menu(self):
        while True :
            print("---------------------------------")
            print("| Admin Menu |")
            print("---------------------------------")
            print("1. Update Policy")
            print("2. Update Claim")
            print("3. Update Risk")
            print("4. View Policy")
            print("5. View Claim")
            print("6. View Risk")
            print("7. Back to Main Menu")
            option = input("Select an option:")
            if option == "1":
                self.policy_management.update_policy()
            elif option == "2":
               self.claim_management.update_claim()
            elif option == "3":
               self.risk_management.update_risk()
            elif option == "4":
               self.policy_management.view_policies()
            elif option == "5":
               self.claim_management.view_claims()
            elif option == "6":
               self.risk_management.view_risks()
            elif option == "7":
                break
            else:
                print("Invalid option. Please try again.")

    def display_agent_menu(self):
        while True :
            print("---------------------------------")
            print("| Agent Menu |")
            print("---------------------------------")
            print("1. Approve Policy")
            print("2. Reject Policy")
            print("3. View Policy")
            print("4. Back to Main Menu")
            option = input("Select an option:")
            if option == "1":
                self.policy_management.approve_policy()
            elif option == "2":
               self.policy_management.approve_policy()
            elif option == "3":
               self.policy_management.view_policies()
            elif option == "4":
                break
            else:
                print("Invalid option. Please try again.")



#/***************
#Class ClaimManagement
#Implemented by Cyndelyn Devung Elisa (97337)
#****************************/

class ClaimManagement:
    def __init__(self):
        self.claims = []
        self.claim_id_counter = 1

    def file_claim(self, username=None):
        if self.claim_id_counter > 1000:
            print("Error: Maximum claim ID limit reached (1000).")
            return
        
        claim_id = self.claim_id_counter
        self.claim_id_counter += 1

        claim_type = input("Enter Claim Type (e.g., Medical, Travel, Insurance, Product Warranty): ")
        date_of_incident = input("Enter Date of Incident/Event (YYYY-MM-DD): ")
        description = input("Enter Description of Claim/Reason: ")
        try:
            amount_claimed = float(input("Enter Amount Claimed: "))
        except ValueError:
            print("Invalid amount. Claim filing aborted.")
            return

        claim_status = "Pending"

        claim = {
            "Claim ID": claim_id,
            "Claim Type": claim_type,
            "Date of Incident": date_of_incident,
            "Description": description,
            "Amount Claimed": amount_claimed,
            "Claim Status": claim_status,
            "Filed By": username  # SIMULATED CR-03: record filer
        }
        self.claims.append(claim)
        print("Claim filed successfully! Here are the details: ")
        for key, value in claim.items():
            if key not in ("Claim Status", "Filed By"):
                print(f"{key}: {value}")

    def view_claims(self, role=None, username=None):
        # SIMULATED CR-03: show customers only their own claims
        claims = self.claims
        if username is not None:
            claims = [c for c in claims if c.get("Filed By") == username]
        if not claims:
            print("No claims have been filed yet.")
        else:
            print("Here are the filed claims:")
            headers = ["Claim ID", "Claim Type", "Date of Incident", "Description", "Amount Claimed", "Claim Status"]

            # Print headers with proper formatting
            print(f"{headers[0]:<12} {headers[1]:<15} {headers[2]:<20} {headers[3]:<30} {headers[4]:<15} {headers[5]:<15}")
            print("-" * 100)  # Line separator

            # Print claim data
            for claim in claims:
                # Filter claims for customers to avoid showing rejected ones
                if role != "Customer" or claim.get("Claim Status") != "Rejected":
                    print(f"{claim['Claim ID']:<12} {claim['Claim Type']:<15} {claim['Date of Incident']:<20} {claim['Description']:<30} {claim['Amount Claimed']:<15} {claim['Claim Status']:<15}")


    def update_claim(self):
        try:
            claim_id_to_update = int(input("Enter the Claim ID to update: "))
        except ValueError:
            print("Invalid Claim ID. Please enter a valid integer.")
            return

        claim_found = False
        for claim in self.claims:
            if claim["Claim ID"] == claim_id_to_update:
                claim_found = True
                claim_type = input("Enter new Claim Type (e.g., Medical, Travel, Insurance, Product Warranty): ")
                date_of_incident = input("Enter new Date of Incident/Event (YYYY-MM-DD): ")
                description = input("Enter new Description of Claim/Reason: ")
                try:
                    amount_claimed = float(input("Enter new Amount Claimed: "))
                except ValueError:
                    print("Invalid amount. Claim update aborted.")
                    return

                claim.update({
                    "Claim Type": claim_type,
                    "Date of Incident": date_of_incident,
                    "Description": description,
                    "Amount Claimed": amount_claimed
                })
                print(f"Claim with Claim ID {claim_id_to_update} has been updated.")
                break

        if not claim_found:
            print("Claim ID not found. Update failed.")

#/****************************
#delete function
#implemented by Asha binti Aziz (97281)
#****************************/

    def delete_claim(self):
        try:
            claim_id_to_delete = int(input("Enter the Claim ID: "))
        except ValueError: 
            print("Invalid Claim ID. Please enter a valid integer.")
            return
        
        claim_found = False
        for claim in self.claims:
            if claim["Claim ID"] == claim_id_to_delete:
                self.claims.remove(claim)
                claim_found = True
                print(f"Claim with Claim ID {claim_id_to_delete} has been deleted.")
                break

        if not claim_found:
            print("Claim ID not found. Deletion failed.")



    def approve_claim(self):
        claim_id_to_approve = int(input("Enter the Claim ID to approve: "))
        claim_found = False
        for claim in self.claims:
            if claim["Claim ID"] == claim_id_to_approve:
                claim["Claim Status"] = "Approved"
                claim_found = True
                print(f"Claim with Claim ID {claim_id_to_approve} has been approved.")
                break
        if not claim_found:
            print("Claim ID not found. Approval failed.")

    def reject_claim(self):
        claim_id_to_reject = int(input("Enter the Claim ID to reject: "))
        claim_found = False
        for claim in self.claims:
            if claim["Claim ID"] == claim_id_to_reject:
                claim["Claim Status"] = "Rejected"
                claim_found = True
                print(f"Claim with Claim ID {claim_id_to_reject} has been rejected.")
                break
        if not claim_found:
            print("Claim ID not found. Rejection failed.")


    def display_policy_management(self):
        while True:
            print("---------------------------------")
            print("| Policy Management Menu        |")
            print("---------------------------------")
            print("1. Submit Policy")
            print("2. View Policies")
            print("3. Cancel Policy")
            print("4. Renew Policy")
            print("5. Cancel Renewal")
            print("6. Back to Main Menu")
            option = input("Select an option: ")
            if option == "1":
                self.policy_management.submit_policy()
            elif option == "2":
                self.policy_management.view_policies()
            elif option == "3":
                self.policy_management.cancel_policy()
            elif option == "4":
                self.policy_management.renew_policy()
            elif option == "5":
                self.policy_management.cancel_renewal()
            elif option == "6":
                break
            else:
                print("Invalid option. Please try again.")
    
    def make_payment(self):
        print("Select a policy to make a payment:")
        # Display active policies to the user
        active_policies = [policy for policy in self.policy_management.policies if policy["Status"] == "Active"]
        if not active_policies:
            print("You have no active policies. Payment cannot be made.")
            return

        for policy in active_policies:
            print(f"{policy['Policy ID']}. {policy['Policy Name']} - Monthly Premium: {policy['Premium Amount']}")

        policy_choice = int(input("Enter the Policy ID to select a policy: "))
        selected_policy = None
        for policy in active_policies:
            if policy["Policy ID"] == policy_choice:
                selected_policy = policy
                break

        if selected_policy:
            # Confirm payment details
            print(f"\nYou selected: {selected_policy['Policy Name']}")
            print(f"Premium amount: {selected_policy['Premium Amount']}")
            confirmation = input("Do you want to proceed with the payment? (yes/no): ").lower()
        
            if confirmation == "yes":
                months_left = self.calculate_payment_duration(selected_policy["Premium Amount"])
                total_balance = selected_policy["Premium Amount"] * months_left
                print(f"Payment successful! You paid: {selected_policy['Premium Amount']}")
                print(f"Balance left: {total_balance - selected_policy['Premium Amount']}")
                print(f"Months remaining to fully pay: {months_left - 1}")
            elif confirmation == "no":
                print("Payment cancelled.")
            else:
                print("Invalid response. Payment not processed.")
        else:
            print("Invalid Policy ID selected.")

#/*******************************
#payment calculation
#implemented by Asha binti Aziz (97281)
#******************************/

    def calculate_payment_duration(self, premium_amount):
        # This function assumes a default of monthly premium payments
        # Here we assume the total coverage cost is for one year (12 months)
        # You can change this logic based on your exact requirements
        yearly_cost = premium_amount * 12  # Assuming 12 months in a year
        print(f"Yearly premium amount is: {yearly_cost}")
        return 12  # Returning 12 months for a typical yearly plan


# Run the system
def run_insurance_system():
    system = InsuranceSystem()
    system.display_main_menu()

if __name__ == "__main__":
    run_insurance_system()
