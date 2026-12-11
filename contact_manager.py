#!/usr/bin/env python3
"""
Contact Management System
A simple application to store, view, edit, and delete contact information.
Uses Tkinter for GUI and JSON for persistent storage.
"""

import json
import os
import re
import tkinter as tk
from tkinter import ttk, messagebox


class ContactManagerGUI:
    """GUI application for managing contacts."""
    
    DATA_FILE = "contacts.json"
    
    def __init__(self, root):
        """Initialize the application, load contacts, and create widgets."""
        self.root = root
        self.contacts = []
        
        self.root.title("Contact Management System")
        self.root.geometry("650x500")
        self.root.resizable(False, False)
        self.root.configure(bg="#f0f0f0")
        
        self.create_widgets()
        self.load_contacts()
        self.refresh_contact_list()
    
    def create_widgets(self):
        """Create and arrange all widgets in the window."""
        # Main frame
        main_frame = ttk.Frame(self.root, padding="15")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Title
        title_label = ttk.Label(
            main_frame,
            text="Contact Management System",
            font=("Helvetica", 16, "bold")
        )
        title_label.grid(row=0, column=0, columnspan=4, pady=(0, 15))
        
        # Input fields frame
        input_frame = ttk.LabelFrame(main_frame, text="Add New Contact", padding="10")
        input_frame.grid(row=1, column=0, columnspan=4, sticky=(tk.W, tk.E), pady=(0, 15))
        
        # Labels and entry fields
        ttk.Label(input_frame, text="Name:", font=("Helvetica", 10)).grid(
            row=0, column=0, sticky=tk.W, padx=(0, 5), pady=5
        )
        self.name_var = tk.StringVar()
        self.name_entry = ttk.Entry(
            input_frame, textvariable=self.name_var, width=25, font=("Helvetica", 10)
        )
        self.name_entry.grid(row=0, column=1, padx=(0, 10), pady=5)
        
        ttk.Label(input_frame, text="Phone:", font=("Helvetica", 10)).grid(
            row=0, column=2, sticky=tk.W, padx=(0, 5), pady=5
        )
        self.phone_var = tk.StringVar()
        self.phone_entry = ttk.Entry(
            input_frame, textvariable=self.phone_var, width=20, font=("Helvetica", 10)
        )
        self.phone_entry.grid(row=0, column=3, padx=(0, 10), pady=5)
        
        ttk.Label(input_frame, text="Email:", font=("Helvetica", 10)).grid(
            row=1, column=0, sticky=tk.W, padx=(0, 5), pady=5
        )
        self.email_var = tk.StringVar()
        self.email_entry = ttk.Entry(
            input_frame, textvariable=self.email_var, width=25, font=("Helvetica", 10)
        )
        self.email_entry.grid(row=1, column=1, columnspan=3, padx=(0, 10), pady=5)
        
        # Buttons
        button_frame = ttk.Frame(input_frame)
        button_frame.grid(row=2, column=0, columnspan=4, pady=10)
        
        self.add_btn = ttk.Button(button_frame, text="ADD", command=self.add_contact, width=10)
        self.add_btn.grid(row=0, column=0, padx=(0, 10))
        
        self.edit_btn = ttk.Button(button_frame, text="EDIT", command=self.edit_contact, width=10)
        self.edit_btn.grid(row=0, column=1, padx=(0, 10))
        
        self.delete_btn = ttk.Button(button_frame, text="DELETE", command=self.delete_contact, width=10)
        self.delete_btn.grid(row=0, column=2, padx=(0, 10))
        
        self.clear_btn = ttk.Button(button_frame, text="CLEAR", command=self.clear_form, width=10)
        self.clear_btn.grid(row=0, column=3)
        
        # Treeview frame
        tree_frame = ttk.LabelFrame(main_frame, text="Contact List", padding="10")
        tree_frame.grid(row=2, column=0, columnspan=4, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(0, 10))
        
        # Scrollbars
        tree_scroll_y = ttk.Scrollbar(tree_frame, orient=tk.VERTICAL)
        tree_scroll_y.grid(row=0, column=1, sticky=tk.NS)
        
        tree_scroll_x = ttk.Scrollbar(tree_frame, orient=tk.HORIZONTAL)
        tree_scroll_x.grid(row=1, column=0, sticky=tk.EW)
        
        # Treeview
        self.tree = ttk.Treeview(
            tree_frame,
            columns=("name", "phone", "email"),
            show="headings",
            yscrollcommand=tree_scroll_y.set,
            xscrollcommand=tree_scroll_x.set,
            selectmode="browse"
        )
        
        # Configure scrollbars
        tree_scroll_y.config(command=self.tree.yview)
        tree_scroll_x.config(command=self.tree.xview)
        
        # Define headings
        self.tree.heading("name", text="Name")
        self.tree.heading("phone", text="Phone")
        self.tree.heading("email", text="Email")
        
        # Define column widths
        self.tree.column("name", width=200, anchor=tk.W)
        self.tree.column("phone", width=150, anchor=tk.W)
        self.tree.column("email", width=250, anchor=tk.W)
        
        self.tree.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Configure grid weights
        tree_frame.grid_rowconfigure(0, weight=1)
        tree_frame.grid_columnconfigure(0, weight=1)
        
        main_frame.grid_rowconfigure(2, weight=1)
        main_frame.grid_columnconfigure(0, weight=1)
        
        # Bind double-click to edit
        self.tree.bind("<Double-1>", lambda e: self.edit_contact())
        
        # Initialize selected contact ID
        self.selected_contact_id = None
    
    def validate_input(self, name, phone, email):
        """
        Validate contact input fields.
        
        Returns:
            tuple: (is_valid, error_message)
        """
        if not name or not name.strip():
            return False, "Name is required."
        
        if not phone or not phone.strip():
            return False, "Phone number is required."
        
        if not email or not email.strip():
            return False, "Email address is required."
        
        # Phone validation: allow digits, spaces, dashes, parentheses, +
        phone_pattern = r'^[\d\s\-\(\)\+]+$'
        if not re.match(phone_pattern, phone):
            return False, "Phone number contains invalid characters."
        
        # Email validation
        email_pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        if not re.match(email_pattern, email):
            return False, "Invalid email format."
        
        return True, ""
    
    def load_contacts(self):
        """Load contacts from JSON file."""
        try:
            if os.path.exists(self.DATA_FILE):
                with open(self.DATA_FILE, 'r') as f:
                    self.contacts = json.load(f)
            else:
                self.contacts = []
        except (json.JSONDecodeError, IOError) as e:
            messagebox.showerror("Error", f"Failed to load contacts: {str(e)}")
            self.contacts = []
    
    def save_contacts(self):
        """Save contacts to JSON file."""
        try:
            with open(self.DATA_FILE, 'w') as f:
                json.dump(self.contacts, f, indent=2)
        except IOError as e:
            messagebox.showerror("Error", f"Failed to save contacts: {str(e)}")
    
    def refresh_contact_list(self):
        """Clear and repopulate the Treeview with current contacts."""
        # Clear existing items
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        # Add contacts
        for contact in self.contacts:
            self.tree.insert(
                "", tk.END,
                values=(contact['name'], contact['phone'], contact['email'])
            )
    
    def clear_form(self):
        """Clear the input form fields."""
        self.name_var.set("")
        self.phone_var.set("")
        self.email_var.set("")
        self.name_entry.focus()
        self.selected_contact_id = None
    
    def add_contact(self):
        """Add a new contact to the list."""
        name = self.name_var.get().strip()
        phone = self.phone_var.get().strip()
        email = self.email_var.get().strip()
        
        # Validate input
        is_valid, error = self.validate_input(name, phone, email)
        if not is_valid:
            messagebox.showerror("Validation Error", error)
            return
        
        # Check for duplicate name
        for contact in self.contacts:
            if contact['name'].lower() == name.lower():
                if messagebox.askyesno("Confirm", "A contact with this name already exists. Overwrite?"):
                    self.delete_contact_by_name(name)
                    break
        
        # Create new contact
        new_contact = {
            'id': len(self.contacts) + 1,
            'name': name,
            'phone': phone,
            'email': email
        }
        
        self.contacts.append(new_contact)
        self.save_contacts()
        self.refresh_contact_list()
        self.clear_form()
        
        messagebox.showinfo("Success", "Contact added successfully!")
    
    def delete_contact_by_name(self, name):
        """Delete a contact by name."""
        self.contacts = [c for c in self.contacts if c['name'].lower() != name.lower()]
    
    def get_selected_contact(self):
        """Get the selected contact from the Treeview."""
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Warning", "Please select a contact to edit.")
            return None
        
        # Get the item values
        item = self.tree.item(selected[0])
        values = item['values']
        
        # Find matching contact in list
        for contact in self.contacts:
            if (contact['name'] == values[0] and 
                contact['phone'] == values[1] and 
                contact['email'] == values[2]):
                return contact
        
        return None
    
    def edit_contact(self):
        """Edit the selected contact."""
        if not self.selected_contact_id and not self.tree.selection():
            messagebox.showwarning("Warning", "Please select a contact to edit.")
            return
        
        # Get selected contact
        if self.tree.selection():
            selected = self.tree.selection()
            item = self.tree.item(selected[0])
            selected_name = item['values'][0]
            
            for contact in self.contacts:
                if contact['name'] == selected_name:
                    self.selected_contact_id = contact['id']
        else:
            messagebox.showwarning("Warning", "Please select a contact to edit.")
            return
        
        # Get form values
        name = self.name_var.get().strip()
        phone = self.phone_var.get().strip()
        email = self.email_var.get().strip()
        
        # Validate input
        is_valid, error = self.validate_input(name, phone, email)
        if not is_valid:
            messagebox.showerror("Validation Error", error)
            return
        
        # Update contact
        for i, contact in enumerate(self.contacts):
            if contact['id'] == self.selected_contact_id:
                self.contacts[i] = {
                    'id': self.selected_contact_id,
                    'name': name,
                    'phone': phone,
                    'email': email
                }
                break
        
        self.save_contacts()
        self.refresh_contact_list()
        self.clear_form()
        
        messagebox.showinfo("Success", "Contact updated successfully!")
    
    def delete_contact(self):
        """Delete the selected contact."""
        if not self.tree.selection():
            messagebox.showwarning("Warning", "Please select a contact to delete.")
            return
        
        selected = self.tree.selection()
        item = self.tree.item(selected[0])
        selected_name = item['values'][0]
        
        if messagebox.askyesno("Confirm", f"Delete contact '{selected_name}'?"):
            # Remove from list
            self.contacts = [c for c in self.contacts if c['name'] != selected_name]
            self.save_contacts()
            self.refresh_contact_list()
            self.clear_form()
            
            messagebox.showinfo("Success", "Contact deleted successfully!")
    
    def populate_form_from_selection(self, event=None):
        """Populate form fields when a row is selected."""
        if not self.tree.selection():
            return
        
        selected = self.tree.selection()
        item = self.tree.item(selected[0])
        values = item['values']
        
        self.name_var.set(values[0])
        self.phone_var.set(values[1])
        self.email_var.set(values[2])


def main():
    """Application entry point."""
    root = tk.Tk()
    app = ContactManagerGUI(root)
    
    # Enable selection highlighting for editing
    app.tree.bind("<<TreeviewSelect>>", app.populate_form_from_selection)
    
    root.mainloop()


if __name__ == "__main__":
    main()