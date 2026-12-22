# ADA examples for Lift <UX type="ssn">

---

## ADA FIX (ssn) from app/src/Pages/Benefits/Claims/RTAA/IdentificationInfo/#index.root.jsx
BEFORE:
```jsx
                            type="section"
                            showIf={
                                AppContext.model.getValue('claimantAuthentication.addSsnIn') ===
                                Lift.Application.AppConstants.yes
                            }>
                            <UX type="row" className="form-row-layout align-items-end">
                            <para className='sr-only' id='concatAria' aria-hidden='true'>{Util.getLabelValue('addssnlbl') +' '+ Util.getLabelValue('addssninfo1') }</para>
                                <UX type="column" className="form-field-column">
                                    <UX
                                        type="ssn"
                                        model="claimantAuthentication.addSsn"
                                        labelKey="addssnlbl"
                                        id="additionalSSN"
```
AFTER (ADA compliant):
```jsx
                            type="section"
                            showIf={
                                AppContext.model.getValue('claimantAuthentication.addSsnIn') ===
                                Lift.Application.AppConstants.yes
                            }>
                            <UX type="row" className="form-row-layout align-items-end">
                                <para className='sr-only' id='concatAria' aria-hidden='true'>{Util.getLabelValue('addssnlbl') + ' ' + Util.getLabelValue('addssninfo1')}</para>
                                <UX type="column" className="form-field-column">
                                    <UX
                                        type="ssn"
                                        model="claimantAuthentication.addSsn"
                                        labelKey="addssnlbl"
                                        id="additionalSSN"
```

---

## ADA COMPLIANT PATTERN (ssn) from app\src\Pages\IB6Discrepancies\#index.root.jsx
```jsx
<UX
                                            id="ssn"
                                            model="ib6DiscrepancySearchModel.ssn"
                                            type="ssn"
                                            labelKey="ssnlbl"
                                            ariaLabelText="ssn"
                                            readOnly={false}
                                            validationRules={'MinLengthValidator:' + 9}
                                            errormessages={{
                                                MinLengthValidator: 'ValidateSsn',
                                            }}
                                        />
```

---

## ADA COMPLIANT PATTERN (ssn) from app\src\Pages\Revenue\AccountMaintenance\ProcessExperienceTransfer\BusinessAcqnSSNInformation\#Index.root.jsx
```jsx
<UX
                                            type="ssn"
                                            model={`ssn[${index}].one`}
                                            validationRules={'MinLengthValidator:' + 9}
                                            ariaLabelText="Please Enter SSN"
                                            errormessages={{
                                                required: 'common_mandatory_validation',
                                                MinLengthValidator: 'ValidateSsn',
                                            }}>
```

---

## ADA COMPLIANT PATTERN (ssn) from app\src\Pages\Revenue\AccountMaintenance\ProcessExperienceTransfer\BusinessAcqnSSNInformation\#Index.root.jsx
```jsx
<UX
                                            type="ssn"
                                            model={`ssn[${index}].two`}
                                            validationRules={'MinLengthValidator:' + 9}
                                            ariaLabelText="Please Enter SSN"
                                            errormessages={{
                                                required: 'common_mandatory_validation',
                                                MinLengthValidator: 'ValidateSsn',
                                            }}>
```

---

## ADA COMPLIANT PATTERN (ssn) from app\src\Pages\Revenue\AccountMaintenance\ProcessExperienceTransfer\BusinessAcqnSSNInformation\#Index.root.jsx
```jsx
<UX
                                            type="ssn"
                                            model={`ssn[${index}].three`}
                                            ariaLabelText="Please Enter SSN"
                                            validationRules={'MinLengthValidator:' + 9}
                                            errormessages={{
                                                required: 'common_mandatory_validation',
                                                MinLengthValidator: 'ValidateSsn',
                                            }}>
```

---

## ADA COMPLIANT PATTERN (ssn) from app\src\Pages\Revenue\AccountMaintenance\ProcessExperienceTransfer\BusinessAcqnSSNInformation\#Index.root.jsx
```jsx
<UX
                                            type="ssn"
                                            model={`ssn[${index}].four`}
                                            ariaLabelText="Please Enter SSN"
                                            validationRules={'MinLengthValidator:' + 9}
                                            errormessages={{
                                                required: 'common_mandatory_validation',
                                                MinLengthValidator: 'ValidateSsn',
                                            }}>
```

---

## ADA COMPLIANT PATTERN (ssn) from app\src\Pages\Revenue\AccountMaintenance\ProcessExperienceTransfer\BusinessTransferSSNInformation\#Index.root.jsx
```jsx
<UX
                                            type="ssn"
                                            model={`ssn[${index}].one`}
                                            ariaLabelText="Please Enter SSN"
                                            validationRules={'MinLengthValidator:' + 9}
                                            errormessages={{
                                                required: 'common_mandatory_validation',
                                                MinLengthValidator: 'ValidateSsn',
                                            }}>
```

---

## ADA COMPLIANT PATTERN (ssn) from app\src\Pages\Revenue\AccountMaintenance\ProcessExperienceTransfer\BusinessTransferSSNInformation\#Index.root.jsx
```jsx
<UX
                                            type="ssn"
                                            model={`ssn[${index}].four`}
                                            validationRules={'MinLengthValidator:' + 9}
                                            ariaLabelText="Please Enter SSN"
                                            errormessages={{
                                                required: 'common_mandatory_validation',
                                                MinLengthValidator: 'ValidateSsn',
                                            }}>
```

---

## ADA COMPLIANT PATTERN (ssn) from app\src\Pages\MultiClaimantIssueDetails\MultiClaimantAsscEmpClaimants\#index.root.jsx
```jsx
<UX
                                            type="ssn"
                                            readOnly={false}
                                            id="claimantSSN"
                                            model="multiClaimantAssociatedEmpViewModel.ssn"
                                            labelKey="claimantssnlbl"
                                            mask="true"
                                            maskIconHidden="fa fa-eye-slash"
                                            maskIconShow="fa fa-eye"
                                            maskLabel={{ show: 'show ssn', hide: 'hide ssn' }}
                                            aria-labelledby="claimantSSN">
```

---

## ADA COMPLIANT PATTERN (ssn) from app\src\Pages\EmployerCertification\ViewCertificationHistory\#index.root.jsx
```jsx
<UX type="ssn"
                                readOnly={false}
                                id="ssn-field"
                                labelKey="ssnlbl"
                                labelSubstituteText={labelErrors.translate('PlanId')}
                                // eslint-disable-next-line no-sequences
                                validationRules={'MinLengthValidator:' + 9, 'CheckSSNForZeros'}
                                errormessages={{
                                    required: 'common_mandatory_validation',
                                    MinLengthValidator: 'ValidateSsn',
                                    CheckSSNForZeros: 'ValidateSsn'
                                }}
                                aria-describedby="ssn-help"

                                model="WorksharePlanSearchModel.ssn"
                                //required={AppContext.model.getValue('WorksharePlanSearchModel.EmpAccNo') === undefined && AppContext.model.getValue('WorksharePlanSearchModel.EmpAccNo') === appConstants.emptyString && AppContext.model.getValue('WorksharePlanSearchModel.EmpAccNo') === null}
                                //showIf="$$emprSave.emprSrcCD==='INTQ' || $$emprSave.emprSrcCD===undefined"
                                placeholder=""

                                maxLength="9"
                                inputMode="numeric"
                            >
```