# ADA examples for Lift <UX type="radioButton">

---

## ADA FIX (radioButton) from app/src/Pages/ReactivateAccount/EmploymentDetails/JobTitleSearchModal/Index.jsx
BEFORE:
```jsx
                }, 100)
            }
        }
    };
    const socCD = (index, row) => (
        <UX radioStyle="radio" type="radioGroup" model="selectedRow" className="hideCustomLabel">
            <UX id={`radio_${index.$id}`} type="radioButton" value={JSON.stringify(row)} ariaLabelText = { Util.getLabelValue('jobtitle') + ' ' + row.title} ></UX>
        </UX>
    );
    const updateOccuData = () => {
        let row = JSON.parse(AppContext.model.getValue('selectedRow'));
        AppContext.model.setValue('emprSave.jobTitle', row.title);
        AppContext.model.setValue('emprSave.primarySocCD', row.socCD);
```
AFTER (ADA compliant):
```jsx
                }, 100)
            }
        }
    };
    const socCD = (index, row) => (
        <UX radioStyle="radio" type="radioGroup" model="selectedRow" className="hideCustomLabel">
            <UX id={`radio_${index.$id}`} type="radioButton" value={JSON.stringify(row)} ariaLabelText={Util.getLabelValue('jobtitle') + ' ' + row.title} ></UX>
        </UX>
    );
    const updateOccuData = () => {
        let row = JSON.parse(AppContext.model.getValue('selectedRow'));
        AppContext.model.setValue('emprSave.jobTitle', row.title);
        AppContext.model.setValue('emprSave.primarySocCD', row.socCD);
```

---

## ADA FIX (radioButton) from app/src/Pages/Advocacy/AdvocateAppealSearch/Index.jsx
BEFORE:
```jsx

    const selectAppeal = (index, row) => {
        if (AppContext.model.getValue('appealSearchResults.length') > 1) {
            return (
                <UX

                     ariaLabelText={Util.getLabelValue('appealID') + " "+`${row.appealID}` }
                    type="checkbox"
                    model={`appealList[${row.$id}].actionIn`}></UX>
            );
        } else if (AppContext.model.getValue('appealSearchResults.length') === 1) {
            return (
                <UX  ariaLabelText={Util.getLabelValue('appealID') + " "+`${row.appealID}` } type="checkbox" model={`appealList[${0}].actionIn`}></UX>
            );
        } else {
            return (
                <UX
                    type="radioButton"
                    model={`appealList[${row.$id}].actionIn`}
```
AFTER (ADA compliant):
```jsx

    const selectAppeal = (index, row) => {
        if (AppContext.model.getValue('appealSearchResults.length') > 1) {
            return (
                <UX

// eslint-disable-next-line no-useless-concat
                    ariaLabelText={Util.getLabelValue('appealID') + " " + `${row.appealID}`}
                    type="checkbox"
                    model={`appealList[${row.$id}].actionIn`}></UX>
            );
        } else if (AppContext.model.getValue('appealSearchResults.length') === 1) {
            return (
// eslint-disable-next-line no-useless-concat
                <UX ariaLabelText={Util.getLabelValue('appealID') + " " + `${row.appealID}`} type="checkbox" model={`appealList[${0}].actionIn`}></UX>
            );
        } else {
            return (
                <UX
                    type="radioButton"
                    model={`appealList[${row.$id}].actionIn`}
```

---

## ADA FIX (radioButton) from app/src/Pages/PUAContinuedClaims/PUAInitQuesEmpDetails/#Index.root.jsx
BEFORE:
```jsx
                                    }}
                                    labelSubstituteText={{
                                        rqstWKDT: AppContext.model.getValue('rqstWKDT'),
                                        endSaturdayDate: AppContext.model.getValue('endSaturdayDate'),
                                        fieldName: Util.getLabelValue('questiononeerror')

                                    }}>
                                    <UX labelKey="yes" type="radioButton" name="workradio" value="Y" ariaLabelText={Util.getLabelValue('questionone') + ' ' + Util.getLabelValue("yes")} />
                                    <UX labelKey="no" type="radioButton" name="workradio" value="N" ariaLabelText={Util.getLabelValue('questionone') + ' ' + Util.getLabelValue("no")} />
                                </UX>
                                <UX type="section" labelKey="stattext">
                                    {' '}
                                </UX>
                                <UX
                                    type="section"
```
AFTER (ADA compliant):
```jsx
                                    }}
                                    labelSubstituteText={{
                                        rqstWKDT: AppContext.model.getValue('rqstWKDT'),
                                        endSaturdayDate: AppContext.model.getValue('endSaturdayDate'),
                                        fieldName: Util.getLabelValue('questiononeerror')

                                    }}
                                    ref-table="YESNO">
                                </UX>
                                <UX type="section" labelKey="stattext">
                                    {' '}
                                </UX>
                                <UX
                                    type="section"
```

---

## ADA FIX (radioButton) from app/src/Pages/PUAContinuedClaims/PUAInitQuesEmpDetails/#Index.root.jsx
BEFORE:
```jsx
                                    labelSubstituteText={{
                                        rqstWKDT: AppContext.model.getValue('rqstWKDT'),
                                        endSaturdayDate: AppContext.model.getValue('endSaturdayDate'),
                                        fieldName: Util.getLabelValue('questiononeerror')

                                    }}>
                                    <UX labelKey="yes" type="radioButton" value="Y" ariaLabelText={Util.getLabelValue('questionone') + ' ' + Util.getLabelValue("yes")} />
                                    <UX labelKey="no" type="radioButton" value="N" ariaLabelText={Util.getLabelValue('questionone') + ' ' + Util.getLabelValue("no")} />
                                </UX>
                                <UX type="section" labelKey="stattext">
                                    {' '}
                                </UX>
                                <UX
                                    type="section"
```
AFTER (ADA compliant):
```jsx
                                    labelSubstituteText={{
                                        rqstWKDT: AppContext.model.getValue('rqstWKDT'),
                                        endSaturdayDate: AppContext.model.getValue('endSaturdayDate'),
                                        fieldName: Util.getLabelValue('questiononeerror')

                                    }}>
                                    <UX labelKey="yes" type="radioButton" name="workradio" value="Y" ariaLabelText={Util.getLabelValue('questionone') + ' ' + Util.getLabelValue("yes")} />
                                    <UX labelKey="no" type="radioButton" name="workradio" value="N" ariaLabelText={Util.getLabelValue('questionone') + ' ' + Util.getLabelValue("no")} />
                                </UX>
                                <UX type="section" labelKey="stattext">
                                    {' '}
                                </UX>
                                <UX
                                    type="section"
```

---

## ADA FIX (radioButton) from app/src/Pages/ModifyWorksharePlan/#index.root.jsx
BEFORE:
```jsx
                            change={onChangeterminate}>
                            <UX id="terminatelbl_1" type="radioButton" value="Y" labelKey="yeslbl" />
                            <UX id="terminatelbl_2" type="radioButton" value="N" labelKey="nolbl" />
                        </UX>
                    </UX>
                    <UX type="row">
                        <UX
                            type="label"
                            labelKey={
                                AppContext.model.getValue('wrkshrupdate.terminate') === appConstants.yes
                                    ? 'reqterminatedatelbl'
                                    : 'terminatedatelbl'
                            }
                            className="col-12 col-sm-6 text-right kv-label"></UX>

                        <UX
                            type="date"
                            labelKey={
                                AppContext.model.getValue('wrkshrupdate.terminate') === appConstants.yes
                                    ? 'reqterminatedatelbl'
                                    : 'terminatedatelbl'
```
AFTER (ADA compliant):
```jsx
                            change={onChangeterminate}>
                            <UX id="terminatelbl_1" type="radioButton" value="Y" labelKey="yeslbl" />
                            <UX id="terminatelbl_2" type="radioButton" value="N" labelKey="nolbl" />
                        </UX>
                    </UX>
                    <UX type="row">
                        <span
                            aria-hidden={AppContext.model.getValue('wrkshrupdate.terminate') === appConstants.yes ? 'true' : undefined}
                            className="col-12 col-sm-6 text-right bold-text">
                            <UX
                                type="label"
                                labelKey={
                                    AppContext.model.getValue('wrkshrupdate.terminate') === appConstants.yes
                                        ? 'reqterminatedatelbl'
                                        : 'terminatedatelbl'
                                }
                            />
                        </span>
                        <UX
                            type="date"
                            labelKey={
                                AppContext.model.getValue('wrkshrupdate.terminate') === appConstants.yes
                                    ? 'reqterminatedatelbl'
                                    : 'terminatedatelbl'
```

---

## ADA FIX (radioButton) from app/src/Pages/ViewAndMaintain/EmploymentDetails/AddEmployment/AddEmployment.jsx
BEFORE:
```jsx
    };

    socCD = (index, row) => {
        const rowId = row?.$id ?? index?.$id ?? index;
        const title = row?.title ?? '';
        return(
            <UX id={`radio_${rowId}`} model="selectedRow" type="radioButton" value={JSON.stringify(row)} ariaLabelText={`${Util.getLabelValue('defaultselect')} ${Util.getLabelValue('occupationlbl')} ${title}`} />
        );
    };
    
    submitRowData = () => {
        if (
            !AppContext.model.getValue('selectedRow') ||
```
AFTER (ADA compliant):
```jsx
    };

    socCD = (index, row) => {
        const rowId = row?.$id ?? index?.$id ?? index;
        const title = row?.title ?? '';
        return(
            <UX id={`radio_${rowId}`} model="selectedRow" type="radioButton" value={JSON.stringify(row)} ariaLabelText={`${Util.getLabelValue('defaultselect')} ${Util.getLabelValue('jobtitlelbl')} ${title}`} />
        );
    };
    
    submitRowData = () => {
        if (
            !AppContext.model.getValue('selectedRow') ||
```

---

## ADA FIX (radioButton) from app/src/Pages/BenefitModule/InitialClaims/InitialClaims.jsx
BEFORE:
```jsx
        }
    };

    socCD = (index, row) => {
        const rowId = row?.$id ?? index?.$id ?? index;
        const title = row?.title ?? '';

        return (
            <UX
                id={`jobtitle-radio_${rowId}`}
                type="radioButton"
                model="selectedRow"
                ariaLabelText={`${Util.getLabelValue('defaultselect')} ${Util.getLabelValue('jobtitle')}${title}`}
                value={JSON.stringify(row)}
            />
        );
    };

    establishSaveandExit = () => {
```
AFTER (ADA compliant):
```jsx
        }
    };

    socCD = (index, row) => {
        const rowId = row?.$id ?? index?.$id ?? index;
        const title = row?.title ?? '';
        const labelText = `${Util.getLabelValue('defaultselect')} ${Util.getLabelValue('jobtitle')} ${title}`;

        return (
            <UX
                id={`jobtitle-radio_${rowId}`}
                type="radioButton"
                model="selectedRow"
                labelText={labelText}
                ariaLabelText={labelText}
                value={JSON.stringify(row)}
            />
        );
    };

    establishSaveandExit = () => {
```

---

## ADA FIX (radioButton) from app/src/Pages/ViewAndMaintain/EmploymentDetails/AddEmployment/AddEmployment.jsx
BEFORE:
```jsx
        AppContext.model.setValue(
            'ShowJobSearchModal',
            !AppContext.model.getValue('ShowJobSearchModal'),
        );
    };

    socCD = (index, row) => (
        <UX radioStyle="radio" type="radioGroup" model="selectedRow" labelText={`${Util.getLabelValue('defaultselect')} ${row.title}`} className="hideCustomLabel">
            <UX id={`radio_${index.$id}`} type="radioButton" value={JSON.stringify(row)}></UX>
        </UX>
    );
    submitRowData = () => {
        if (
            !AppContext.model.getValue('selectedRow') ||
            AppContext.model.getValue('selectedRow').length === Lift.Application.AppConstants.zero
        ) {
            AppContext.notification.error('key:selectError');
```
AFTER (ADA compliant):
```jsx
        AppContext.model.setValue(
            'ShowJobSearchModal',
            !AppContext.model.getValue('ShowJobSearchModal'),
        );
    };

    socCD = (index, row) => {
        const rowId = row?.$id ?? index?.$id ?? index;
        const title = row?.title ?? '';
        return(
            <UX id={`radio_${rowId}`} model="selectedRow" type="radioButton" value={JSON.stringify(row)} ariaLabelText={`${Util.getLabelValue('defaultselect')} ${Util.getLabelValue('occupationlbl')} ${title}`} />
        );
    };
    
    submitRowData = () => {
        if (
            !AppContext.model.getValue('selectedRow') ||
            AppContext.model.getValue('selectedRow').length === Lift.Application.AppConstants.zero
        ) {
            AppContext.notification.error('key:selectError');
```

---

## ADA FIX (radioButton) from app/src/Pages/Advocacy/AdvocateAppealSearch/Index.jsx
BEFORE:
```jsx

    const selectAppeal = (index, row) => {
        if (AppContext.model.getValue('appealSearchResults.length') > 1) {
            return (
                <UX

                    ariaLabelText={Util.getLabelValue('Select')}
                    type="checkbox"
                    model={`appealList[${row.$id}].actionIn`}></UX>
            );
        } else if (AppContext.model.getValue('appealSearchResults.length') === 1) {
            return (
                <UX ariaLabelText={Util.getLabelValue('Select')} type="checkbox" model={`appealList[${0}].actionIn`}></UX>
            );
        } else {
            return (
                <UX
                    type="radioButton"
                    model={`appealList[${row.$id}].actionIn`}
```
AFTER (ADA compliant):
```jsx

    const selectAppeal = (index, row) => {
        if (AppContext.model.getValue('appealSearchResults.length') > 1) {
            return (
                <UX

                     ariaLabelText={Util.getLabelValue('appealID') + " "+`${row.appealID}` }
                    type="checkbox"
                    model={`appealList[${row.$id}].actionIn`}></UX>
            );
        } else if (AppContext.model.getValue('appealSearchResults.length') === 1) {
            return (
                <UX  ariaLabelText={Util.getLabelValue('appealID') + " "+`${row.appealID}` } type="checkbox" model={`appealList[${0}].actionIn`}></UX>
            );
        } else {
            return (
                <UX
                    type="radioButton"
                    model={`appealList[${row.$id}].actionIn`}
```

---

## ADA FIX (radioButton) from app/src/Pages/IB5/#index.root.jsx
BEFORE:
```jsx
                        radioStyle="radio"
                        type="radioGroup"
                        vertical-align="true"
                        model="selectedRadioBtn"
                        className="hide-error radio-group-vertical"
                        required
                        name="ib5ExceptionReasonGroup"
                        errormessages={{ required: 'common_mandatory_validation', }}>
                        <UX labelKey="clmntelgbllbl" type="radioButton" value="detIssuedIn" />
                        <UX labelKey="clmntelgbldetlbl" type="radioButton" value="redetIssuedIn" />
                        <UX
                            labelKey="wagesinsufflbl"
```
AFTER (ADA compliant):
```jsx
                        radioStyle="radio"
                        type="radioGroup"
                        vertical-align="true"
                        model="selectedRadioBtn"
                        className="hide-error radio-group-vertical"
                        required
                        ariaLabelText={Util.getLabelValue('IB5DispositionHdr')}
                        name="ib5ExceptionReasonGroup"
                        errormessages={{ required: 'common_mandatory_validation', }}>
                        <UX labelKey="clmntelgbllbl" type="radioButton" value="detIssuedIn" />
                        <UX labelKey="clmntelgbldetlbl" type="radioButton" value="redetIssuedIn" />
                        <UX
                            labelKey="wagesinsufflbl"
```

---

## ADA FIX (radioButton) from app/src/Pages/RTAA/Certification/#index.root.jsx
BEFORE:
```jsx
                                errormessages={{ required: 'common_mandatory_validation' }}
                                labelSubstituteText={labelErrors.translate('Confirmation')}>
                                <UX labelKey="Yes" type="radioButton" name="confirnmation" value="Y" />
                                <UX labelKey="No" type="radioButton" name="confirnmation" value="N" />
                            </UX>
                        </UX>
                        <p class="sr-only" id="dialogue1" aria-hidden="true">{Util.getLabelValue('opensadialog')}</p>
                        <UX type="row">
                            <UX type="section" sectionType="span" labelKey="CertificationNote"></UX>
                            <UX
                                type="hyperLink"
                                labelKey="dataprivacylbl"
                                className="checkBoxTextAlign justify-content-center prelimCheckBox text-decoration-none data-privacy-link-dtmb"
```
AFTER (ADA compliant):
```jsx
                                errormessages={{ required: 'common_mandatory_validation' }}
                                labelSubstituteText={labelErrors.translate('Confirmation')}>
                                <UX labelKey="Yes" type="radioButton" name="confirnmation" value="Y" />
                                <UX labelKey="No" type="radioButton" name="confirnmation" value="N" />
                            </UX>
                        </UX>
                        <p class="sr-only" id="dialogue1" aria-hidden="true">{appConstants.opensamodal}</p>
                        <UX type="row">
                            <UX type="section" sectionType="span" labelKey="CertificationNote"></UX>
                            <UX
                                type="hyperLink"
                                labelKey="dataprivacylbl"
                                className="checkBoxTextAlign justify-content-center prelimCheckBox text-decoration-none data-privacy-link-dtmb"
```

---

## ADA FIX (radioButton) from app/src/Pages/ApplicationInfra/EmailRecepients/#index.root.jsx
BEFORE:
```jsx
                    </UX>
                </UX>


                <UX type="row">
                    <p className="sr-only" id="radiocheckbox">{Util.getLabelValue('radiocheckactivate')}</p>
                    <div className="form-section-spacing" role='radiogroup' aria-label={AppContext.model.getValue('labelKey')}>
                        <div className="radio-group-horizontal">
                            <UX
                                id="defrec"
                                labelKey="defaultreceipts"
                                type="radioButton"
                                value="defrec"
                                model="defaultrec"
```
AFTER (ADA compliant):
```jsx
                    </UX>
                </UX>


                <UX type="row">
                    <p className="sr-only" id="radiocheckbox">{Util.getLabelValue('radiocheckactivate')}</p>
                    <div className="form-section-spacing">
                        <UX
                            type="radioGroup"
                            className="radio-group-horizontal"
                            labelKey="recepientSelectionlbl"
                            ariaLabelText={AppContext.model.getValue('labelKey')}>
                            <UX
                                id="defrec"
                                labelKey="defaultreceipts"
                                type="radioButton"
                                value="defrec"
                                model="defaultrec"
```

---

## ADA FIX (radioButton) from app/src/Pages/ReactivateAccount/EmploymentDetails/JobTitleSearchModal/Index.jsx
BEFORE:
```jsx
                }
                AppContext.model.setValue('ShowJobSearchGrid', true);
            }
        }
    };
    const socCD = (index, row) => (
        <UX radioStyle="radio" type="radioGroup" model="selectedRow"  className="hideCustomLabel">
            <UX id={`radio_${index.$id}`} type="radioButton" name="occupation" value={JSON.stringify(row)} ariaLabelText = { Util.getLabelValue('jobtitle') + ' ' + row.title} ></UX>
        </UX>
    );
    const updateOccuData = () => {
        let row = JSON.parse(AppContext.model.getValue('selectedRow'));
        AppContext.model.setValue('emprSave.jobTitle', row.title);
        AppContext.model.setValue('emprSave.primarySocCD', row.socCD);
```
AFTER (ADA compliant):
```jsx
                }
                AppContext.model.setValue('ShowJobSearchGrid', true);
            }
        }
    };
    const socCD = (index, row) => (
        <UX radioStyle="radio" type="radioGroup" model="selectedRow" className="hideCustomLabel">
            <UX id={`radio_${index.$id}`} type="radioButton" name="occupation" value={JSON.stringify(row)} ariaLabelText={Util.getLabelValue('jobtitle') + ' ' + row.title} ></UX>
        </UX>
    );
    const updateOccuData = () => {
        let row = JSON.parse(AppContext.model.getValue('selectedRow'));
        AppContext.model.setValue('emprSave.jobTitle', row.title);
        AppContext.model.setValue('emprSave.primarySocCD', row.socCD);
```

---

## ADA FIX (radioButton) from app/src/Pages/Benefits/NonMonetary/Advocacy/AdvocateAppealSearch/Index.jsx
BEFORE:
```jsx
    };

    const selectAppeal = (index, row) => {
        if (AppContext.model.getValue('appealSearchResults.length') > 1) {
            return (
                <UX
                    arialabel={Util.getLabelValue('defaultselect')}
                    ariaLabelText={Util.getLabelValue('select')}
                    type="checkbox"
                    model={`appealList[${row.$id}].actionIn`}></UX>
            );
        } else if (AppContext.model.getValue('appealSearchResults.length') === 1) {
            return (
                <UX arialabel={Util.getLabelValue('defaultselect')} ariaLabelText={Util.getLabelValue('select')} type="checkbox" model={`appealList[${0}].actionIn`}></UX>
            );
        } else {
            return (
                <UX
                    type="radioButton"
                    model={`appealList[${row.$id}].actionIn`}
```
AFTER (ADA compliant):
```jsx
    };

    const selectAppeal = (index, row) => {
        if (AppContext.model.getValue('appealSearchResults.length') > 1) {
            return (
                <UX
                    
                    ariaLabelText={Util.getLabelValue('select')}
                    type="checkbox"
                    model={`appealList[${row.$id}].actionIn`}></UX>
            );
        } else if (AppContext.model.getValue('appealSearchResults.length') === 1) {
            return (
                <UX ariaLabelText={Util.getLabelValue('select')} type="checkbox" model={`appealList[${0}].actionIn`}></UX>
            );
        } else {
            return (
                <UX
                    type="radioButton"
                    model={`appealList[${row.$id}].actionIn`}
```

---

## ADA FIX (radioButton) from app/src/Pages/Benefits/Claims/ViewAndMaintain/TRA/AddTAAPetition/#index.root.jsx
BEFORE:
```jsx
                        vertical-align="false">
                        <UX
                            labelKey="stateemp"
                            id="stateemployer"
                            type="radioButton"
                            value="Y"
                            ariaLabelText={Util.getLabelValue('stateemparia')}
                        />
                        <UX
                            labelKey="nonstateemp"
                            id="nonstateemployer"
                            type="radioButton"
                            value="N"
                            ariaLabelText={Util.getLabelValue('nonstateemparia')}
                        />
                    </UX>
                    <UX type="row">
                        <UX type="column" className="pl-2">
                            <UX groupAlign="right" type="buttonGroup" className="button-group-right-aligned">
                                <UX
```
AFTER (ADA compliant):
```jsx
                        vertical-align="false">
                        <UX
                            labelKey="stateemp"
                            id="stateemployer"
                            type="radioButton"
                            value="Y"
                            ariaLabelText={Util.getLabelValue('stateemp')}
                        />
                        <UX
                            labelKey="nonstateemp"
                            id="nonstateemployer"
                            type="radioButton"
                            value="N"
                            ariaLabelText={Util.getLabelValue('nonstateemp')}
                        />
                    </UX>
                    <UX type="row">
                        <UX type="column" className="pl-2">
                            <UX groupAlign="right" type="buttonGroup" className="button-group-right-aligned">
                                <UX
```

---

## ADA FIX (radioButton) from app/src/Pages/Benefits/Claims/InitialClaims/InitialClaims.jsx
BEFORE:
```jsx

    establishSaveandExit = () => {
        EstablishClaim.establishSaveandExit();
    };

    selectEmployer = (index, row) => {
        return (
            <UX
                type="radioButton"
                ariaLabelText={Util.getLabelValue('Emplbl') + ' ' + `${row.employer.entityNA}`}
                value={JSON.stringify(row)}
                model="selectedEmployer"

            />
        );
    };
```
AFTER (ADA compliant):
```jsx

    establishSaveandExit = () => {
        EstablishClaim.establishSaveandExit();
    };

    selectEmployer = (index, row) => {
        const ariaLabel = Util.getLabelValue('FEINlbl') + ' ' + row.employer.fein;
        return (
            <UX
                type="radioButton"
                ariaLabelText={ariaLabel}
                value={JSON.stringify(row)}
                model="selectedEmployer"

            />
        );
    };
```

---

## ADA FIX (radioButton) from app/src/Pages/Benefits/Claims/InitialClaims/InitialClaims.jsx
BEFORE:
```jsx

        return (
            <UX
                id={`jobtitle-radio_${rowId}`}
                type="radioButton"
                model="selectedRow"
                ariaLabelText={`${Util.getLabelValue('defaultselect')} ${title}`}
                value={JSON.stringify(row)}
            />
        );
    };

    establishSaveandExit = () => {
```
AFTER (ADA compliant):
```jsx

        return (
            <UX
                id={`jobtitle-radio_${rowId}`}
                type="radioButton"
                model="selectedRow"
                ariaLabelText={`${Util.getLabelValue('defaultselect')} ${Util.getLabelValue('jobtitle')}${title}`}
                value={JSON.stringify(row)}
            />
        );
    };

    establishSaveandExit = () => {
```

---

## ADA FIX (radioButton) from app/src/Pages/Benefits/NonMonetary/MultiClaimantIssueDetails/MultiClaimantSearchMaintenance/#index.root.jsx
BEFORE:
```jsx
    const selectRadio = (colData, rowData, index) => {
        return (
            <UX
                id={`radio_${rowData.$id}`}
                type="radioButton"
                model="isSelectedRadio"
                ariaLabelText="defaultselect"
                value={JSON.stringify({
                    mulClmntIssueID: rowData.mulClmntIssueID,
                    mulClmntIssueSeqNU: rowData.mulClmntIssueSeqNU,
                    statusCD: rowData.statusCD,
                })}></UX>
        );
```
AFTER (ADA compliant):
```jsx
    const selectRadio = (colData, rowData, index) => {
        return (
            <UX
                id={`radio_${rowData.$id}`}
                type="radioButton"
                model="isSelectedRadio"
                ariaLabelText={`${Util.getLabelValue('defaultselect')} ${Util.getLabelValue('emprnahdr')} ${rowData.emprNA}`}
                value={JSON.stringify({
                    mulClmntIssueID: rowData.mulClmntIssueID,
                    mulClmntIssueSeqNU: rowData.mulClmntIssueSeqNU,
                    statusCD: rowData.statusCD,
                })}></UX>
        );
```

---

## ADA FIX (radioButton) from app/src/Pages/Benefits/Claims/InitialClaims/InitialClaims.jsx
BEFORE:
```jsx
    };

    selectEmployer = (index, row) => {
        return (
            <UX
                type="radioButton"
                ariaLabelText={`${row.employer.entityNA}`}
                value={JSON.stringify(row)}
                model="selectedEmployer"

            />
        );
    };
```
AFTER (ADA compliant):
```jsx
    };

    selectEmployer = (index, row) => {
        return (
            <UX
                type="radioButton"
                ariaLabelText={Util.getLabelValue('Emplbl') + ' ' + `${row.employer.entityNA}`}
                value={JSON.stringify(row)}
                model="selectedEmployer"

            />
        );
    };
```

---

## ADA FIX (radioButton) from app/src/Pages/Benefits/Claims/InitialClaims/InitialClaims.jsx
BEFORE:
```jsx
    };

    selectEmployer = (index, row) => {
        return (
            <UX
                type="radioButton"
                ariaLabelText={Util.getLabelValue('employerlegalname') + ' ' + `${row.employer.entityNA}`}
                value={JSON.stringify(row)}
                model="selectedEmployer"

            />
        );
    };
```
AFTER (ADA compliant):
```jsx
    };

    selectEmployer = (index, row) => {
        return (
            <UX
                type="radioButton"
                ariaLabelText={`${row.employer.entityNA}`}
                value={JSON.stringify(row)}
                model="selectedEmployer"

            />
        );
    };
```

---

## ADA FIX (radioButton) from app/src/Pages/Benefits/Claims/InitialClaims/InitialClaims.jsx
BEFORE:
```jsx
        } else {
            this.fdrlpagination.pagination.options.hideSizePerPage = false;
            this.fdrlpagination.pagination.options.hidePageListOnlyOnePage = false;
        }
    };

    socCD = (index, row) => (
        <UX radioStyle="radio" type="radioGroup" model="selectedRow" labelText={`${Util.getLabelValue('defaultselect')} ${row.title}`} className="hideCustomLabel">
            <UX
                type="radioButton"
                value={JSON.stringify(row)}></UX>
        </UX>
    );

    establishSaveandExit = () => {
        EstablishClaim.establishSaveandExit();
    };

    selectEmployer = (index, row) => {
        return (
            <UX
                type="radioButton"
                ariaLabelText={Util.getLabelValue('employerlegalname') + ' ' + `${row.employer.entityNA}`}
                value={JSON.stringify(row)}
                model="selectedEmployer"
               
            />
        );
    };

    employmentType = (index, row) => {
        switch (row.emprTypeCD) {
```
AFTER (ADA compliant):
```jsx
        } else {
            this.fdrlpagination.pagination.options.hideSizePerPage = false;
            this.fdrlpagination.pagination.options.hidePageListOnlyOnePage = false;
        }
    };

    socCD = (index, row) => {
        const rowId = row?.$id ?? index?.$id ?? index;
        const title = row?.title ?? '';

        return (
            <UX
                id={`jobtitle-radio_${rowId}`}
                type="radioButton"
                model="selectedRow"
                ariaLabelText={`${Util.getLabelValue('defaultselect')} ${title}`}
                value={JSON.stringify(row)}
            />
        );
    };

    establishSaveandExit = () => {
        EstablishClaim.establishSaveandExit();
    };

    selectEmployer = (index, row) => {
        return (
            <UX
                type="radioButton"
                ariaLabelText={Util.getLabelValue('employerlegalname') + ' ' + `${row.employer.entityNA}`}
                value={JSON.stringify(row)}
                model="selectedEmployer"

            />
        );
    };

    employmentType = (index, row) => {
        switch (row.emprTypeCD) {
```

---

## ADA FIX (radioButton) from app/src/Pages/Benefits/Workshare/EmployerCertification/SelectWorksharePlan/#index.root.jsx
BEFORE:
```jsx
        AppContext.model.setValue('totalcount', response.data.totalCount);
    }
    AppContext.model.setValue('showSpinner', false);
};


const formatDate = (_colData, rowData, index) => {
    return (
        <UX id={`date-${index}`} type="section" sectionType="span">
            {getDate(_colData, 'MM/DD/yyyy')}
        </UX>
    );
};

const selectedFileFormat = (rowData, index) => {
    return <UX radioStyle="radio" className="mt-0 mb-2 hideCustomLabel" type="radioGroup"
        change={() => {
            AppContext.model.setValue("selectedValue", index)
            AppContext.model.setValue("selectedRow", index.$id)
        }}
        model="selectedRow" labelText={`${Util.getLabelValue('defaultselect')} ${index.affGroupNA}`}>
        <UX id={`$id`} ariaLabelText="selecwrksplnheader" type="radioButton" value={index.$id}
        ></UX>
    </UX>
};

const contentLoader = async (type, data) => {
    try {

        if ((type === 'pagination' || type === 'sort')) {
```
AFTER (ADA compliant):
```jsx
        AppContext.model.setValue('totalcount', response.data.totalCount);
    }
    AppContext.model.setValue('showSpinner', false);
};



const createDateFormatter = (columnId) => (_colData, rowData, index) => {
    const uniqueId = rowData.$id || index;
    return (
        <UX id={`date-${columnId}-${uniqueId}`} type="section" sectionType="span">
            {getDate(_colData, 'MM/DD/yyyy')}
        </UX>
    );
};

const formatPlanCreateDate = createDateFormatter('planCreateDT');
const formatPlanStartDate = createDateFormatter('planEffBeginDT');
const formatPlanEndDate = createDateFormatter('planEffEndDT');

const selectedFileFormat = (rowData, index) => {
    return (
        <UX
            className="mt-0 mb-2"
            id={index.$id}
            ariaLabelText={Util.getLabelValue('selecwrksplnheader') + ' ' + index.workshareID}
            type="radioButton"
            change={() => {
                AppContext.model.setValue("selectedValue", index)
                AppContext.model.setValue("selectedRow", index.$id)
            }}
            model="selectedRow"
            value={index.$id} ></UX>
    )
};

const contentLoader = async (type, data) => {
    try {

        if ((type === 'pagination' || type === 'sort')) {
```

---

## ADA FIX (radioButton) from app/src/Pages/Benefits/Claims/InitialClaims/InitialClaims.jsx
BEFORE:
```jsx
        }
    };

    socCD = (index, row) => (
        <UX radioStyle="radio" type="radioGroup" model="selectedRow" labelText={`${Util.getLabelValue('defaultselect')} ${row.title}`} className="hideCustomLabel">
            <UX
                id={`radio_${index.$id}`}
                type="radioButton"
                ariaLabelText={`radio_${index.$id}`}
                value={JSON.stringify(row)}></UX>
        </UX>
    );

    establishSaveandExit = () => {
        EstablishClaim.establishSaveandExit();
```
AFTER (ADA compliant):
```jsx
        }
    };

    socCD = (index, row) => (
        <UX radioStyle="radio" type="radioGroup" model="selectedRow" labelText={`${Util.getLabelValue('defaultselect')} ${row.title}`} className="hideCustomLabel">
            <UX
                type="radioButton"
                value={JSON.stringify(row)}></UX>
        </UX>
    );

    establishSaveandExit = () => {
        EstablishClaim.establishSaveandExit();
```

---

## ADA COMPLIANT PATTERN (radioButton) from wageupload\src\Pages\Index.jsx
```jsx
<UX type="radioButton" ariaLabelText={index.fileType} value={index.fileTypeCode}>
```

---

## ADA COMPLIANT PATTERN (radioButton) from app\src\Pages\ExtensionProgram\ExtensionProgram.jsx
```jsx
<UX
                                                key={uuidv4()}
                                                id={compVal.code}
                                                type="radioButton"
                                                ariaLabelText={compVal.code}
                                                value={compVal.code}
                                                text={compVal.description}
                                            />
```

---

## ADA COMPLIANT PATTERN (radioButton) from app\src\Pages\IBIQSearch\IBIQSearch.jsx
```jsx
<UX name={`rowClick_${index}`} text={row.state} type="radioButton" value={index} aria-label={Util.getLabelValue('ariaSelect') + row.state} className="radio-button" />
```

---

## ADA COMPLIANT PATTERN (radioButton) from app\src\Pages\IBIQWageInquiry\IBIQWageInquiry.jsx
```jsx
<UX
                id={radioId}
                text={row.emprname}
                type="radioButton"
                model="selectedEmployer"
                ariaLabelText={Lift.Application.AppConstants.employer + " " + row.emprname}
                value={index}
            />
```

---

## ADA COMPLIANT PATTERN (radioButton) from app\src\Pages\InitialClaims\InitialClaims.jsx
```jsx
<UX
                id={`jobtitle-radio_${rowId}`}
                type="radioButton"
                model="selectedRow"
                ariaLabelText={labelText}
                value={JSON.stringify(row)}
            />
```

---

## ADA COMPLIANT PATTERN (radioButton) from app\src\Pages\InitialClaims\InitialClaims.jsx
```jsx
<UX
                type="radioButton"
                ariaLabelText={ariaLabel}
                value={JSON.stringify(row)}
                model="selectedEmployer"

            />
```

---

## ADA COMPLIANT PATTERN (radioButton) from app\src\Pages\InitialClaims\InitialClaims.jsx
```jsx
<UX
                key={`editDataBtnGroup_${index}`}
                type="radioButton"
                // eslint-disable-next-line no-useless-concat
                ariaLabelText={Util.getLabelValue('lstemplbl') + ' ' + `${row.emprNA}`}
                className="hideRequiredLabel"
                value={row.claimEmprID}
                model="sepSelectedemployerRecord"
            />
```

---

## ADA COMPLIANT PATTERN (radioButton) from app\src\Pages\InitialClaims\InitialClaims.jsx
```jsx
<UX
                    key={`editDataBtnGroup_${index}`}
                    type="radioButton"
                    ariaLabelText={Util.getLabelValue('lstemplbl') + ' ' + row.emprNA}
                    value={row.claimEmprID}
                    model="accSelectedemployerRecord"
                />
```

---

## ADA COMPLIANT PATTERN (radioButton) from app\src\Pages\WorksharePlanSearch\#index.root.jsx
```jsx
<UX
            id={`radio-${index.$id}`}
            className="mt-0 mb-2"
            radioStyle="radio"
            type="radioButton"
            readOnly={false}
            key={`${index.$id}`}
            model="selectedRow"
            value={index.$id}
            change={() => {
                AppContext.model.setValue('selectedValue', index);
                AppContext.model.setValue('selectedRow', index.$id);
            }}
            ariaLabelText={`${Util.getLabelValue('PlanNumberlbl')} ${index.workshareID}`}
        >
```

---

## ADA COMPLIANT PATTERN (radioButton) from app\src\Pages\ViewAndMaintain\TRA\AddTAAPetition\#index.root.jsx
```jsx
<UX
                            labelKey="stateemp"
                            id="stateemployer"
                            type="radioButton"
                            value="Y"
                            ariaLabelText={Util.getLabelValue('stateemp')}
                        />
```

---

## ADA COMPLIANT PATTERN (radioButton) from app\src\Pages\ViewAndMaintain\TRA\AddTAAPetition\#index.root.jsx
```jsx
<UX
                            labelKey="nonstateemp"
                            id="nonstateemployer"
                            type="radioButton"
                            value="N"
                            ariaLabelText={Util.getLabelValue('nonstateemp')}
                        />
```

---

## ADA COMPLIANT PATTERN (radioButton) from app\src\Pages\ViewAndMaintain\TRA\AddWaiverDetails\#index.root.jsx
```jsx
<UX
                                    id="lblradiobtnHealthOption"
                                    aria-labelledby="WaiverRsnLegend lblradiobtnHealthOption"
                                    labelKey="lblradiobtnHealthOption"
                                    model="waiverDetailsViewModel.waiverReason"
                                    type="radioButton"
                                    name="waiverName"
                                    ariaLabelText={Util.getLabelValue('lblrsnforwaiver') + Util.getLabelValue('selectOptionlbl') + Util.getLabelValue('lblradiobtnHealthOption')}
                                    value="HTPP">
```

---

## ADA COMPLIANT PATTERN (radioButton) from app\src\Pages\ViewAndMaintain\TRA\AddWaiverDetails\#index.root.jsx
```jsx
<UX
                                        id="lblradiobtnTaaAprvd"
                                        aria-labelledby="WaiverRsnLegend lblradiobtnTaaAprvd"
                                        labelKey="lblradiobtnTaaAprvd"
                                        name="waiverName"
                                        model="waiverDetailsViewModel.waiverReason"
                                        type="radioButton"
                                        ariaLabelText={Util.getLabelValue('lblradiobtnTaaAprvd')}
                                        value="ATNV">
```

---

## ADA COMPLIANT PATTERN (radioButton) from app\src\Pages\ViewAndMaintain\TRA\AddWaiverDetails\#index.root.jsx
```jsx
<UX
                                            id="lblradiobtnTran60Days"
                                            aria-labelledby="TaaAprvd lblradiobtnTran60Days"
                                            labelKey="lblradiobtnTran60Days"
                                            type="radioButton"
                                            ariaLabelText={Util.getLabelValue('lblradiobtnTran60Days')}
                                            value="SXTY">
```

---

## ADA COMPLIANT PATTERN (radioButton) from app\src\Pages\ViewAndMaintain\TRA\AddWaiverDetails\#index.root.jsx
```jsx
<UX
                                            id="lblradiobtnTran180Days"
                                            aria-labelledby="TaaAprvd lblradiobtnTran180Days"
                                            labelKey="lblradiobtnTran180Days"
                                            type="radioButton"
                                            ariaLabelText={Util.getLabelValue('lblradiobtnTran180Days')}
                                            value="EHTY">
```

---

## ADA COMPLIANT PATTERN (radioButton) from app\src\Pages\ViewAndMaintain\TRA\AddWaiverDetails\#index.root.jsx
```jsx
<UX
                                        id="lblradiobtnTraNotAvlbl"
                                        aria-labelledby="WaiverRsnLegend lblradiobtnTraNotAvlbl"
                                        labelKey="lblradiobtnTraNotAvlbl"
                                        model="waiverDetailsViewModel.waiverReason"
                                        type="radioButton"
                                        name="waiverName"
                                        ariaLabelText={Util.getLabelValue('lblradiobtnTraNotAvlbl')}
                                        value="TNAV">
```

---

## ADA COMPLIANT PATTERN (radioButton) from app\src\Pages\ViewAndMaintain\TRA\AddWaiverDetails\#index.root.jsx
```jsx
<UX
                                            id="lblradiobtnTranNotAccessible"
                                            aria-labelledby="TraNotAvlbl lblradiobtnTranNotAccessible"
                                            labelKey="lblradiobtnTranNotAccessible"
                                            type="radioButton"
                                            ariaLabelText={Util.getLabelValue('lblradiobtnTranNotAccessible')}
                                            value="NACC">
```

---

## ADA COMPLIANT PATTERN (radioButton) from app\src\Pages\ViewAndMaintain\TRA\AddWaiverDetails\#index.root.jsx
```jsx
<UX
                                            id="lblradiobtnTranRsnblCost"
                                            aria-labelledby="TraNotAvlbl lblradiobtnTranRsnblCost"
                                            labelKey="lblradiobtnTranRsnblCost"
                                            type="radioButton"
                                            ariaLabelText={Util.getLabelValue('lblradiobtnTranRsnblCost')}
                                            value="RCST">
```

---

## ADA COMPLIANT PATTERN (radioButton) from app\src\Pages\ViewAndMaintain\TRA\AddWaiverDetails\#index.root.jsx
```jsx
<UX
                                            id="lblradiobtnTranFundNotAval"
                                            aria-labelledby="TraNotAvlbl lblradiobtnTranFundNotAval"
                                            labelKey="lblradiobtnTranFundNotAval"
                                            type="radioButton"
                                            ariaLabelText={Util.getLabelValue('lblradiobtnTranFundNotAval')}
                                            value="NVAL">
```

---

## ADA COMPLIANT PATTERN (radioButton) from app\src\Pages\ViewAndMaintain\EmploymentDetails\AddEmployment\AddEmployment.jsx
```jsx
<UX id={`radio_${rowId}`} model="selectedRow" type="radioButton" value={JSON.stringify(row)} ariaLabelText={`${Util.getLabelValue('defaultselect')} ${Util.getLabelValue('jobtitlelbl')} ${title}`} />
```