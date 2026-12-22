# ADA examples for Lift <UX type="phone">

---

## ADA COMPLIANT PATTERN (phone) from app\src\Pages\IB14Request\#index.root.jsx
```jsx
<UX
                                                        model="employerData.fullWorkAddr.telNU"
                                                        type="phone"
                                                        labelKey="phonelbl"
                                                        maxLength="20"
                                                        ariaLabelText={`${Util.getLabelValue('workaddresslbl')} ${Util.getLabelValue('phonelbl')}`}
                                                        disabled={!AppContext.model.getValue('isNew')}
                                                        required
                                                        labelSubstituteText={LabelErrors.translate('phonelbl')}
                                                        errormessages={{ required: 'common_mandatory_validation', }}
                                                        autoComplete={Lift.AppConfig.autocompleteValue || 'off'} />
```

---

## ADA COMPLIANT PATTERN (phone) from app\src\Pages\IB14Request\#index.root.jsx
```jsx
<UX
                                                        model="employerData.fullPayrollAddr.telNU"
                                                        type="phone"
                                                        labelKey="phonelbl"
                                                        maxLength="20"
                                                        ariaLabelText={`${Util.getLabelValue('payrolladdresslbl')} ${Util.getLabelValue('phonelbl')}`}
                                                        disabled={!AppContext.model.getValue('isNew')}
                                                        required
                                                        labelSubstituteText={LabelErrors.translate('phonelbl')}
                                                        errormessages={{ required: 'common_mandatory_validation', }}
                                                        autoComplete={Lift.AppConfig.autocompleteValue || 'off'} />
```

---

## ADA COMPLIANT PATTERN (phone) from app\src\Pages\Revenue\Appeals\NewAppeal\StaffRequestInfomation\#Index.root.jsx
```jsx
<UX
                                    type="phone"
                                    required={
                                        AppContext.model.getValue(
                                            'requestInfo.representativeInfo',
                                        ) === 'true'
                                    }
                                    showIf={
                                        AppContext.model.getValue(
                                            'requestInfo.representativeInfo',
                                        ) === 'true'
                                    }
                                    placeholder="(000)-000-0000"
                                    labelKey="phoneNumber"
                                    ariaLabelText="phoneNumber of the Representative"
                                    model="requestInfo.reprtvTelNu"
                                    labelSubstituteText={LabelErrors.translate('phoneNumber')}
                                    validationRules="PhoneNumberValidator"
                                    errormessages={{
                                        required: 'common_mandatory_validation',
                                        PhoneNumberValidator: 'errormsgforhometelno',
                                    }}>
```

---

## ADA COMPLIANT PATTERN (phone) from app\src\Pages\Revenue\AccountMaintenance\Seasons\SeasonalApplicationSummary\#Index.root.jsx
```jsx
<UX
                                    type="phone"
                                    id="phonenumber"
                                    inputMode="numeric"
                                    placeholder="(000)-000-0000"
                                    maxLength="10"
                                    model="seasonsmodel.telephone"
                                    labelKey="seasonsummaryphone"
                                    required
                                    ariaLabelText="Telephone Number"
                                    labelSubstituteText={labelErrors.translate(
                                        'seasonsummaryphoneerrormsg',
                                    )}
                                    errormessages={{
                                        required: 'common_mandatory_validation',
                                    }}
                                    autoComplete={Lift.AppConfig.autocompleteValue || 'off'}>
```

---

## ADA COMPLIANT PATTERN (phone) from .claude\worktrees\to-column-sorting-72fcb9\app\src\UXModule\ExperianAutoComplete\ExperianAutoComplete.jsx
```jsx
<UX
                                    id={props.id}
                                    type="phone"
                                    ariaLabelText={props.ariaLabelText}
                                    showIf={
                                        props.showPhoneExtNumber === undefined
                                            ? true
                                            : props.showPhoneExtNumber
                                    }
                                    required={
                                        props.required &&
                                        (props.showPhoneExtNumber === undefined
                                            ? true
                                            : props.showPhoneExtNumber)
                                    }
                                    model={props.appContextName + '.telNU'}
                                    labelSubstituteText={LabelErrors.translate('phonenu')}
                                    validationRules={'TelPhoneValidation'}
                                    disabled={props.disabled}
                                    errormessages={{
                                        required: 'common_mandatory_validation',
                                        TelPhoneValidation: 'errormsgforhometelno',
                                    }}>
```

---

## ADA COMPLIANT PATTERN (phone) from .claude\worktrees\to-column-sorting-72fcb9\app\src\Pages\Revenue\AccountMaintenance\Seasons\SeasonalApplicationSummary\#Index.root.jsx
```jsx
<UX
                                    type="phone"
                                    id="phonenumber"
                                    inputMode="numeric"
                                    placeholder="(000)-000-0000"
                                    maxLength="10"
                                    model="seasonsmodel.telephone"
                                    labelKey="seasonsummaryphone"
                                    required
                                    ariaLabelText="Telephone Number"
                                    labelSubstituteText={labelErrors.translate(
                                        'seasonsummaryphoneerrormsg',
                                    )}
                                    errormessages={{
                                        required: 'common_mandatory_validation',
                                    }}>
```