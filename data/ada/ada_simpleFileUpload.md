# ADA examples for Lift <UX type="simpleFileUpload">

---

## ADA COMPLIANT PATTERN (simpleFileUpload) from wageupload\src\Security\GenericFileUpload.jsx
```jsx
<UX
                type="simpleFileUpload"
                uxButtonProps={{
                    ...props.dropZoneInputProps,
                    'aria-label': props.ariaLabel || 'file upload', // Dynamically add aria-label to the input element
                }}
                dropZoneInputProps={{
                    ...props.dropZoneInputProps,
                    'aria-label': props.ariaLabel || 'file upload', // Dynamically add aria-label to the input element
                }}
                {...props}
                onDropAccepted={handleDropAccepted}
            />
```

---

## ADA COMPLIANT PATTERN (simpleFileUpload) from app\src\Security\GenericFileUpload.jsx
```jsx
<UX
                    type="simpleFileUpload"
                    uxButtonProps={{
                        ...props.dropZoneInputProps,
                        className: props.disabled ? 'disabledfileupload' : '',
                        'aria-label': props.ariaLabel || 'file upload', // Dynamically add aria-label to the input element
                    }}
                    dropZoneInputProps={{
                        ...props.dropZoneInputProps,
                        'aria-label': props.ariaLabel || 'file upload', // Dynamically add aria-label to the input element
                    }}
                    {...props}
                    onDropAccepted={handleDropAcceptedWithoutCompress}
                />
```