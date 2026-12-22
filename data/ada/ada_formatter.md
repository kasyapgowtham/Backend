# ADA examples for Lift <UX type="formatter">

---

## ADA COMPLIANT PATTERN (formatter) from app\src\Pages\Revenue\Payments\ViewPayment\NineFourtySearchResults\#Index.root.jsx
```jsx
<UX
                                            id="fein"
                                            model="searchresultmodel.fein"
                                            type="formatter"
                                            autoComplete={Lift.AppConfig.autocompleteValue || 'off'}
                                            ariaLabel="Federal Employer Identification Number (FEIN)"
                                            formatTo="##-#######"
                                            placeholder="XX-XXXXXXX"
                                            formatType="fein"
                                            disabled={AppContext.model.getValue('editableField') !== true}
                                            showIf={
                                                Lift.Application.Security.getProfile().userTP ===
                                                Lift.Application.AppConstants.staff
                                            }
                                            validationRules="FeinValidator|BadFeinValidator"
                                            errormessages={{ "FeinValidator": "invalidfein", "BadFeinValidator": "invalidfein" }}
                                        >
```

---

## ADA COMPLIANT PATTERN (formatter) from .claude\worktrees\to-column-sorting-72fcb9\app\src\Pages\Revenue\Payments\ViewPayment\NineFourtySearchResults\#Index.root.jsx
```jsx
<UX
                                            id="fein"
                                            model="searchresultmodel.fein"
                                            type="formatter"
                                            ariaLabel="Federal Employer Identification Number (FEIN)"
                                            formatTo="##-#######"
                                            placeholder="XX-XXXXXXX"
                                            formatType="fein"
                                            disabled={AppContext.model.getValue('editableField') !== true}
                                            showIf={
                                                Lift.Application.Security.getProfile().userTP ===
                                                Lift.Application.AppConstants.staff
                                            }
                                            validationRules="FeinValidator|BadFeinValidator"
                                            errormessages={{ "FeinValidator": "invalidfein", "BadFeinValidator": "invalidfein" }}
                                        >
```