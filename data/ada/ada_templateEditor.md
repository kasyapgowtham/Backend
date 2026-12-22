# ADA examples for Lift <UX type="templateEditor">

---

## ADA FIX (templateEditor) from app/src/Pages/Index.jsx
BEFORE:
```jsx
                                username: AppContext.model.getValue('username'),
                            },
                        })
                    }>
                </UX>
            </UX>
            <Timepicker
                model={`contactusschedulelist[test].enableTime`}
                ariaLabel={'Wed'}
                defaultValue={enableDateobj}
                timeSteps={{ minutes: 1 }}
                required="true"
            ></Timepicker>
            <ModalError
                errorType="error"
                showIf={AppContext.model.getValue('isModalError')}
                closeButtonIcon="fa fa-times fa-2x">
                {AppContext.model.getValue('modalErrorMsgs')}
            </ModalError>
            <UX
                type='templateEditor'
                className="richtexteditor-border"
                templateText={AppContext.model.getValue('templateTxt')}
                appContextModel='generatedText'></UX>
            <UX type="section" sectionType="span" showIf={!Lift.AppConfig.AuthenticationByPass || (Lift.AppConfig.AuthenticationByPass && !AuthBypass)}>
                <UX type="header" labelKey="ufactshdr" showIf={showLogin}></UX>
                <UX
                    type="button"
                    mode="primary"
                    showIf={showLogin}
```
AFTER (ADA compliant):
```jsx
                                username: AppContext.model.getValue('username'),
                            },
                        })
                    }>
                </UX>
            </UX>
            <UX type="section" sectionType="span" showIf={!Lift.AppConfig.AuthenticationByPass || (Lift.AppConfig.AuthenticationByPass && !AuthBypass)}>
                <UX type="header" labelKey="ufactshdr" showIf={showLogin}></UX>
                <UX
                    type="button"
                    mode="primary"
                    showIf={showLogin}
```

---

## ADA FIX (templateEditor) from app/src/Pages/Index.jsx
BEFORE:
```jsx
                                username: AppContext.model.getValue('username'),
                            },
                        })
                    }>
                </UX>
            </UX>
            <UX type="section" sectionType="span" showIf={!Lift.AppConfig.AuthenticationByPass || (Lift.AppConfig.AuthenticationByPass && !AuthBypass)}>
                <UX type="header" labelKey="ufactshdr" showIf={showLogin}></UX>
                <UX
                    type="button"
                    mode="primary"
                    showIf={showLogin}
```
AFTER (ADA compliant):
```jsx
                                username: AppContext.model.getValue('username'),
                            },
                        })
                    }>
                </UX>
            </UX>
            <Timepicker
                model={`contactusschedulelist[test].enableTime`}
                ariaLabel={'Wed'}
                defaultValue={enableDateobj}
                timeSteps={{ minutes: 1 }}
                required="true"
            ></Timepicker>
            <ModalError
                errorType="error"
                showIf={AppContext.model.getValue('isModalError')}
                closeButtonIcon="fa fa-times fa-2x">
                {AppContext.model.getValue('modalErrorMsgs')}
            </ModalError>
            <UX
                type='templateEditor'
                className="richtexteditor-border"
                templateText={AppContext.model.getValue('templateTxt')}
                appContextModel='generatedText'></UX>
            <UX type="section" sectionType="span" showIf={!Lift.AppConfig.AuthenticationByPass || (Lift.AppConfig.AuthenticationByPass && !AuthBypass)}>
                <UX type="header" labelKey="ufactshdr" showIf={showLogin}></UX>
                <UX
                    type="button"
                    mode="primary"
                    showIf={showLogin}
```