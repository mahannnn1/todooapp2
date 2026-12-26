class FormValidator {
    static validateTaskTitle(title) {
        const errors = [];
        if (!title || title.trim() === '') errors.push('عنوان وظیفه نمی‌تواند خالی باشد');
        if (title && title.length > 200) errors.push('عنوان وظیفه نمی‌تواند بیشتر از 200 کاراکتر باشد');
        return { valid: errors.length === 0, errors: errors };
    }
    
    static validateDescription(description) {
        const errors = [];
        if (description && description.length > 300) errors.push('توضیحات نمی‌تواند بیشتر از 300 کاراکتر باشد');
        return { valid: errors.length === 0, errors: errors };
    }
    
    static validateTaskForm(title, description) {
        const errors = [];
        const titleValidation = this.validateTaskTitle(title);
        const descValidation = this.validateDescription(description);
        errors.push(...titleValidation.errors);
        errors.push(...descValidation.errors);
        return {
            valid: titleValidation.valid && descValidation.valid,
            errors: errors
        };
    }
}