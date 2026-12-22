# ADA examples for Lift <UX type="timepicker">

---

## ADA COMPLIANT PATTERN (timepicker) from .claude\worktrees\to-column-sorting-72fcb9\app\src\Pages\Staff\Administration\ContactUsScheduler\#Index.root.jsx
```jsx
<UX
                type="timepicker"
                model={`contactusschedulelist[${col}].enableTime`}
                ariaLabel={row.dayOfWeek}
                defaultValue={enableDateobj}
                timeSteps={{ minutes: 1 }}
                disabled={secureComp}
                required="true"
            >
```

---

## ADA COMPLIANT PATTERN (timepicker) from .claude\worktrees\to-column-sorting-72fcb9\app\src\Pages\Staff\Administration\ContactUsScheduler\#Index.root.jsx
```jsx
<UX
                type="timepicker"
                model={`contactusschedulelist[${col}].disableTime`}
                ariaLabel={row.dayOfWeek}
                disabled={secureComp}
                defaultValue={disableDateobj}
                timeSteps={{ minutes: 1 }}
            >
```