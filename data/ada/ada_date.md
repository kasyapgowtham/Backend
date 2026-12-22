# ADA examples for Lift <UX type="date">

---

## ADA FIX (date) from app/src/Pages/EligiblityMonetaryIssues/IssueDetails/MonetaryProtestIssue/EarningsinExcess/Index.jsx
BEFORE:
```jsx
                            <UX type="column" className="col-12 col-sm-3 text-left">
                                <UX
                                    id="involvedweeklbl"
                                    type="date"
                                    labelKey="involvedweeklbl"
                                    className="hideCustomLabel"
                                    ariaLabelText={Util.getLabelValue('involvedweeklbl')}
                                    maxDate={Lift.Sugar.Date.create(getCurrentDate())}
                                    model="earnings.weekEndingDT"
                                    validationRules="SaturdayDateValidation"
                                    errormessages={{
                                        SaturdayDateValidation: 'saturdayerrormsg',
                                    }}></UX>
```
AFTER (ADA compliant):
```jsx
                            <UX type="column" className="col-12 col-sm-3 text-left">
                                <UX
                                    id="involvedweeklbl"
                                    type="date"
                                    labelKey="involvedweeklbl"
                                    className="hideCustomLabel"
                                    maxDate={Lift.Sugar.Date.create(getCurrentDate())}
                                    model="earnings.weekEndingDT"
                                    validationRules="SaturdayDateValidation"
                                    errormessages={{
                                        SaturdayDateValidation: 'saturdayerrormsg',
                                    }}></UX>
```

---

## ADA FIX (date) from app/src/Pages/ModifyWorksharePlan/#index.root.jsx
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

## ADA FIX (date) from app/src/Pages/ReactivateAccount/EmploymentDetails/OutOfStateEmploymentDetails/#Index.root.jsx
BEFORE:
```jsx
                                        required: 'common_mandatory_validation',
                                    }}></UX>
                                <UX
                                    selector="#EmptBgDt"
                                    position="top"
                                    type="tooltip"
                                    ariaLabel={Util.getLabelValue('EmploymentStartDate') + ' '
                                        + Util.getLabelValue('tooltip')}
                                    tooltipIcon="fa fa-info-circle"
                                    labelKey="EmptBgDtTooltip"></UX>
                            </UX>
                            <UX type="column" md="6" className="date-field-container">
                                <UX
                                    id="EmptEndDt"
                                    type="date"
                                    className="form-field-consistent"
```
AFTER (ADA compliant):
```jsx
                                        required: 'common_mandatory_validation',
                                    }}></UX>
                                <UX
                                    selector="#EmptBgDt"
                                    position="top"
                                    type="tooltip"
                                    labelKey="EmptBgDtTooltip"
                                    ariaLabel={Util.getLabelValue('EmploymentStartDate') + '  ' + Util.getLabelValue('tooltip') + '  ' + Util.getLabelValue('EmptBgDtTooltip')}
                                    tooltipIcon="fa fa-info-circle"></UX>
                            </UX>
                            <UX type="column" md="6" className="date-field-container">
                                <UX
                                    id="EmptEndDt"
                                    type="date"
                                    className="form-field-consistent"
```

---

## ADA FIX (date) from app/src/Pages/ViewAndMaintain/TRA/AddTAAPetition-Non-ColoradoEmployerInformation/#index.root.jsx
BEFORE:
```jsx
                            required></UX>

                        <UX
                            linkWith="certDate"
                            position="top"
                            type="tooltip"
                            ariaLabel={Util.getLabelValue('certificationdate') + ' '
                                + Util.getLabelValue('tooltip')}
                            tooltipIcon="fa fa-info-circle"
                            labelKey="certificationdatetooltip"></UX>
                    </UX>
                    <UX type="column" className="pl-0 ux-col-md-6 ux-col-sm-12 ux-col-xs12">
                        <UX
                            type="date"
                            monthDropdown
                            yearDropdown
```
AFTER (ADA compliant):
```jsx
                            required></UX>

                        <UX
                            linkWith="certDate"
                            position="top"
                            type="tooltip"
                            labelKey="certificationdatetooltip"
                            ariaLabel={Util.getLabelValue('certificationdate') + '  '
                                + Util.getLabelValue('tooltip') + '  ' + Util.getLabelValue('certificationdatetooltip')}
                            tooltipIcon="fa fa-info-circle"></UX>
                    </UX>
                    <UX type="column" className="pl-0 ux-col-md-6 ux-col-sm-12 ux-col-xs12">
                        <UX
                            type="date"
                            monthDropdown
                            yearDropdown
```

---

## ADA FIX (date) from app/src/Pages/ViewAndMaintain/TRA/AddTAAPetition-Non-ColoradoEmployerInformation/#index.root.jsx
BEFORE:
```jsx
                            required></UX>

                        <UX
                            linkWith="certDate"
                            position="top"
                            type="tooltip"
                            tooltipIcon="fa fa-info-circle"
                            labelKey="certificationdatetooltip"></UX>
                    </UX>
                    <UX type="column" className="pl-0 ux-col-md-6 ux-col-sm-12 ux-col-xs12">
                        <UX
                            type="date"
```
AFTER (ADA compliant):
```jsx
                            required></UX>

                        <UX
                            linkWith="certDate"
                            position="top"
                            type="tooltip"
                            ariaLabel={Util.getLabelValue('certificationdate') + ' '
                                + Util.getLabelValue('tooltip')}
                            tooltipIcon="fa fa-info-circle"
                            labelKey="certificationdatetooltip"></UX>
                    </UX>
                    <UX type="column" className="pl-0 ux-col-md-6 ux-col-sm-12 ux-col-xs12">
                        <UX
                            type="date"
```

---

## ADA FIX (date) from app/src/Pages/ViewAndMaintain/TRA/AddTAAPetition-Non-ColoradoEmployerInformation/#index.root.jsx
BEFORE:
```jsx
                            }}
                            required></UX>
                        <UX
                            linkWith="expDate"
                            position="top"
                            type="tooltip"
                            tooltipIcon="fa fa-info-circle"
                            labelKey="expirationdatetooltip"></UX>
                    </UX>
                    <UX type="column" className="pl-0 ux-col-md-6 ux-col-sm-12 ux-col-xs12">
                        <UX
                            type="date"
```
AFTER (ADA compliant):
```jsx
                            }}
                            required></UX>
                        <UX
                            linkWith="expDate"
                            position="top"
                            type="tooltip"
                            ariaLabel={Util.getLabelValue('expirationdate') + ' '
                                + Util.getLabelValue('tooltip')}
                            tooltipIcon="fa fa-info-circle"
                            labelKey="expirationdatetooltip"></UX>
                    </UX>
                    <UX type="column" className="pl-0 ux-col-md-6 ux-col-sm-12 ux-col-xs12">
                        <UX
                            type="date"
```

---

## ADA FIX (date) from app/src/Pages/Benefits/Claims/PUA/PUAUnemploymentAssitanceInitialQuestions/#Index.root.jsx
BEFORE:
```jsx
                                <UX type="column">
                                    <UX
                                        showIf={AppContext.model.getValue('canShowSPDate') === 'Y'}
                                        type="date"
                                        className="datefieldmaxresolution datewidthclass"
                                        labelKey="soleproprietor"
                                        ariaLabelText="What was the last date you worked and earned as sole proprietor, partner or corporate office"
                                        monthDropdown
                                        yearDropdown
                                        model="claimDua.selfEmpSolePropLstDT"
                                        required={AppContext.model.getValue('canShowSPDate') === 'Y'}
                                        labelSubstituteText={labelErrors.translate('soleproprietor')}
                                        errormessages={{
```
AFTER (ADA compliant):
```jsx
                                <UX type="column">
                                    <UX
                                        showIf={AppContext.model.getValue('canShowSPDate') === 'Y'}
                                        type="date"
                                        className="datefieldmaxresolution datewidthclass"
                                        labelKey="soleproprietor"
                                        monthDropdown
                                        yearDropdown
                                        model="claimDua.selfEmpSolePropLstDT"
                                        required={AppContext.model.getValue('canShowSPDate') === 'Y'}
                                        labelSubstituteText={labelErrors.translate('soleproprietor')}
                                        errormessages={{
```

---

## ADA FIX (date) from app/src/Pages/Benefits/Claims/ViewAndMaintain/TRA/AddExtenuatingDetails/#index.root.jsx
BEFORE:
```jsx
                            labelKey="lbldecdate"
                            aria-describedby="decdate-error"
                            labelSubstituteText={labelErrors.translate('decdate')}
                            errormessages={{
                                required: 'common_mandatory_validation',
                            }}>
                                <span id ="decdate-error" hidden aria-live="assertive">{Util.getLabelValue('arialbldecdate')}</span>
                           </UX>
                    </UX>
                    <UX type="column" className="pl-0 ux-col-md-6 ux-col-sm-12 ux-col-xs12">
                        <UX
                            model="extenuatingDetailsViewModel.extenuatingDT"
                            type="date"
                            id="txtExtenuatingEndDate"
```
AFTER (ADA compliant):
```jsx
                            labelKey="lbldecdate"
                            aria-describedby="decdate-error"
                            labelSubstituteText={labelErrors.translate('decdate')}
                            errormessages={{
                                required: 'common_mandatory_validation',
                            }}>
                            <span id="decdate-error" hidden aria-live="assertive">{Util.getLabelValue('arialbldecdate')}</span>
                        </UX>
                    </UX>
                    <UX type="column" className="pl-0 ux-col-md-6 ux-col-sm-12 ux-col-xs12">
                        <UX
                            model="extenuatingDetailsViewModel.extenuatingDT"
                            type="date"
                            id="txtExtenuatingEndDate"
```

---

## ADA FIX (date) from app/src/Pages/Benefits/Claims/ActivateNationalEmergency/ActivateExtnPua/#index.root.jsx
BEFORE:
```jsx
                                labelSubstituteText={LabelErrors.translate('prgmbegindt')}
                                errormessages={{
                                    required: 'common_mandatory_validation',
                                    SundayDateValidation: 'sundayDateErrorMsg',
                                }}
                                labelKey="prgmbegindt"
                                model="activateDua.dstrPrgmBgnDT"></UX>
                        </UX>
                        <UX type="column" className="col-md-3 pl-0">
                            <UX
                                type="date"
                                required
```
AFTER (ADA compliant):
```jsx
                                labelSubstituteText={LabelErrors.translate('prgmbegindt')}
                                errormessages={{
                                    required: 'common_mandatory_validation',
                                    SundayDateValidation: 'sundayDateErrorMsg',
                                }}
                                labelKey="prgmbegindt"
                                ariaLabelText="Program Begin Date"
                                model="activateDua.dstrPrgmBgnDT"></UX>
                        </UX>
                        <UX type="column" className="col-md-3 pl-0">
                            <UX
                                type="date"
                                required
```

---

## ADA FIX (date) from app/src/Pages/Benefits/Claims/ActivateNationalEmergency/ActivateExtnPua/#index.root.jsx
BEFORE:
```jsx
                                required
                                labelSubstituteText={LabelErrors.translate('duaancmtdt')}
                                errormessages={{
                                    required: 'common_mandatory_validation',
                                }}
                                labelKey="duaancmtdt"
                                model="activateDua.duaAnncmntDT"></UX>
                        </UX>
                    </UX>
                    <UX type="row" className="pt-2 ">
                        <UX type="column" className="col-md-3 pl-0">
                            <UX type="date" labelKey="issuedt" model="activateDua.pressRelDT"></UX>
```
AFTER (ADA compliant):
```jsx
                                required
                                labelSubstituteText={LabelErrors.translate('duaancmtdt')}
                                errormessages={{
                                    required: 'common_mandatory_validation',
                                }}
                                labelKey="duaancmtdt"
                                ariaLabelText="Disaster Announcement Date"
                                model="activateDua.duaAnncmntDT"></UX>
                        </UX>
                    </UX>
                    <UX type="row" className="pt-2 ">
                        <UX type="column" className="col-md-3 pl-0">
                            <UX type="date" labelKey="issuedt" model="activateDua.pressRelDT"></UX>
```

---

## ADA FIX (date) from app/src/Pages/Revenue/AccountMaintenance/SearchClientRates/TpaRateFileDownload/#Index.root.jsx
BEFORE:
```jsx
                            }}
                            errormessages={{
                                TPAStartDateComparisonValidator: 'fromdate',
                            }}></UX>
                    </UX>
                    <UX type="column" className="col-xl-6 col-md-6 col-sm-6">
                        <UX type="date" labelKey="to" id="DateTo" ariaLabelText="Date Range to" model="tpa.to" maxDate="today"
                            change={() => {
                                UXPage.clearValidations();
                            }}></UX>
                    </UX>
                </UX>
                <UX type="row">
```
AFTER (ADA compliant):
```jsx
                            }}
                            errormessages={{
                                TPAStartDateComparisonValidator: 'fromdate',
                            }}></UX>
                    </UX>
                    <UX type="column" className="col-xl-6 col-md-6 col-sm-6">
                        <UX type="date" labelKey="to" id="DateTo" ariaLabelText="Date Range to" model="tpa.to" maxDate="today" readOnly={false}
                            change={() => {
                                UXPage.clearValidations();
                            }}></UX>
                    </UX>
                </UX>
                <UX type="row">
```

---

## ADA FIX (date) from app/src/Pages/Benefits/NonMonetary/Advocacy/AdvocacyInvoice/Index.jsx
BEFORE:
```jsx
        return (
            <UX
                id={`delete_${row.$id}`}
                symbol="far fa-trash-alt"
                className="icon-primary cursor-pointer"
                type="icon"
                click={() => {
                    deleteNote(row);
                }}></UX>
        );
    };

    const Service = (index, row) => {
        return (
            <UX
                ref-table="SERVICE_TYPES"
                defaultOption="true"
                ariaLabelText = {Util.getLabelValue('service')}
                model={`serviceDetailsSearch[${row.$id}].serviceType`}
                type="select"></UX>
        );
    };

    const Datee = (index, row) => {
        return (
            <UX
                type="date"
                maskedLabelKey = {Util.getLabelValue('datee')}
                model={`serviceDetailsSearch[${row.$id}].seriveDate`}></UX>
        );
    };
    const Delete = (index, row) => {
        return (
            <UX type="section">
```
AFTER (ADA compliant):
```jsx
        return (
            <UX
                id={`delete_${row.$id}`}
                symbol="far fa-trash-alt"
                className="icon-primary cursor-pointer"
                type="icon"
                tabIndex="0"
                ariaLabel={Util.getLabelValue('DeleteNoteAria') + ' ' + row.createUser}
                click={() => {
                    deleteNote(row);
                }}></UX>
        );
    };

    const Service = (index, row) => {
        return (
            <UX
                id={`serviceDetailsSearchService${row.$id}`}
                ref-table="SERVICE_TYPES"
                defaultOption="true"
                labelKey="service"
                className="hideCustomLabel"
                model={`serviceDetailsSearch[${row.$id}].serviceType`}
                type="select"></UX>
        );
    };

    const Datee = (index, row) => {
        return (
            <UX
                id={`serviceDetailsSearchDate${row.$id}`}
                type="date"
                labelKey="datee"
                className="hideCustomLabel"
                model={`serviceDetailsSearch[${row.$id}].seriveDate`}></UX>
        );
    };
    const Delete = (index, row) => {
        return (
            <UX type="section">
```

---

## ADA FIX (date) from app/src/Pages/Benefits/Claims/DUA/County/#index.root.jsx
BEFORE:
```jsx
const checkboxClickAffCounties = (_colData, _rowData, index) => {
    return (
        <UX
            key={_rowData.code}
            id={`checkboxClick-${_rowData.code}`}
            type="checkbox"
            arialabelledby={`checkboxClick-${_rowData.code}`}
            change={(e) => {
                removeAffectedCounties(e, _rowData);
            }}
            model={`affectedCounties[${_rowData.code}].selected`}
        />
    );
};
const rowtextDateBegin = (_colData, _rowData, index) => {
    return (
        <UX
            key={_rowData.code}
            id={`rowtextDateBegin-${_rowData.code}`}
            type="date"
            change={() => {
                setBeginDateValue(_rowData);
            }}
            model={`nonAffectedCountiesDates.[${_rowData.code}].claimBeginDT`}
```
AFTER (ADA compliant):
```jsx
const checkboxClickAffCounties = (_colData, _rowData, index) => {
    return (
        <UX
            key={_rowData.code}
            id={`checkboxClick-${_rowData.code}`}
            type="checkbox"
            ariaLabelText={`${_rowData.display || _rowData.name || _rowData.code}` + ' ' + Util.getLabelValue('county')}
            change={(e) => {
                removeAffectedCounties(e, _rowData);
            }}
            model={`affectedCounties[${_rowData.code}].selected`}
        />
    );
};
const rowtextDateBegin = (_colData, _rowData, index) => {
    return (
        <UX
            key={_rowData.code}
            labelKey="applicationbegin"
            className="hideCustomLabel"
            id={`rowtextDateBegin-${_rowData.code}`}
            type="date"
            change={() => {
                setBeginDateValue(_rowData);
            }}
            model={`nonAffectedCountiesDates.[${_rowData.code}].claimBeginDT`}
```

---

## ADA COMPLIANT PATTERN (date) from app\src\Pages\PenaltyDetail\#index.root.jsx
```jsx
<UX
                                type="date"
                                ariaLabelText="penaltyDt"
                                model="overPaymentPenaltie.postDT"
                                minDate={shortDate(
                                    Lift.Sugar.Date.create(
                                        AppContext.model.getValue('overPaymentPenaltie.detDT'),
                                    ),
                                )}
                                maxDate={Lift.Sugar.Date.create(getCurrentDate())}
                                showIf={!AppContext.model.getValue('isEdit')}
                                className="ux-col-md-6 pl-0 text-left m-auto font-size-16"
                                errormessages={{
                                    required: 'datereqerr',
                                    maxDate: 'datevalderr',
                                    minDate: 'datevalderr',
                                }}
                            >
```

---

## ADA COMPLIANT PATTERN (date) from app\src\Pages\UCXDetailsResponse\#index.root.jsx
```jsx
<UX
                id={`lostDaysBegin-${index}`}
                model={`ucxDetailsResponseModel.lostDays[${index}].daysLostBeginDT`}
                disabled={AppContext.model.getValue('isDisable')}
                type="date"
                key={`lostDaysBegin-${index}`}
                yearDropdown={true}
                monthDropdown={true}
// eslint-disable-next-line no-useless-concat
                ariaLabelText={Util.getLabelValue('dayslostlbl') + ' ' + Util.getLabelValue('periodstartdatelbl') + ' ' + `${index + 1}`}
                className="d-flex justify-content-between align-items-center gap-1">
```

---

## ADA COMPLIANT PATTERN (date) from app\src\Pages\UCXDetailsResponse\#index.root.jsx
```jsx
<UX
                id={`lostDaysEnd-${index}`}
                model={`ucxDetailsResponseModel.lostDays[${index}].daysLostEndDT`}
                disabled={AppContext.model.getValue('isDisable')}
                type="date"
                key={`lostDaysEnd-${index}`}
                yearDropdown={true}
                monthDropdown={true}
// eslint-disable-next-line no-useless-concat
                ariaLabelText={Util.getLabelValue('dayslostlbl') + ' ' + Util.getLabelValue('periodenddatelbl') + ' ' + `${index + 1}`}
                className="d-flex justify-content-between align-items-center gap-1">
```

---

## ADA COMPLIANT PATTERN (date) from app\src\Pages\ViewAndMaintain\TRA\AddBreakDetails\#index.root.jsx
```jsx
<UX
                                    type="date"
                                    labelKey="brkstrtdt"
                                    monthDropdown
                                    yearDropdown
                                    required
                                    model="breakDetailsViewModel.breakStartDat"
                                    errormessages={{
                                        required: 'common_mandatory_validation',
                                    }}
                                    aria-describedby="brkstrtdt-error"
                                    labelSubstituteText={LabelErrors.translate('brkstrtdt')}
                                >
```

---

## ADA COMPLIANT PATTERN (date) from app\src\Pages\ViewAndMaintain\TRA\AddBreakDetails\#index.root.jsx
```jsx
<UX
                                    type="date"
                                    monthDropdown
                                    yearDropdown
                                    labelKey="brkeddt"
                                    required
                                    validationRules={`DateComparisonValidator:${AppContext.model.getValue(
                                        'breakDetailsViewModel.breakStartDat',
                                    )}`}
                                    aria-describedby="brkeddt-error"
                                    labelSubstituteText={labelErrors.translate('brkeddt')}
                                    errormessages={{
                                        required: 'common_mandatory_validation',
                                        DateComparisonValidator: 'strtdterrmsg',
                                    }}
                                    model="breakDetailsViewModel.breakEndDat">
```

---

## ADA COMPLIANT PATTERN (date) from app\src\Pages\ViewAndMaintain\TRA\AddExtenuatingDetails\#index.root.jsx
```jsx
<UX
                            model="extenuatingDetailsViewModel.decisionDT"
                            type="date"
                            id="txtDecDate"
                            required
                            monthDropdown
                            yearDropdown
                            labelKey="lbldecdate"
                            aria-describedby="decdate-error"
                            labelSubstituteText={labelErrors.translate('decdate')}
                            errormessages={{
                                required: 'common_mandatory_validation',
                            }}>
```

---

## ADA COMPLIANT PATTERN (date) from app\src\Pages\ViewAndMaintain\TRA\AddExtenuatingDetails\#index.root.jsx
```jsx
<UX
                            model="extenuatingDetailsViewModel.extenuatingDT"
                            type="date"
                            id="txtExtenuatingEndDate"
                            monthDropdown
                            yearDropdown
                            required
                            labelKey="lblextenuatingenddate"
                            aria-describedby="extenuatingenddate-error"
                            labelSubstituteText={labelErrors.translate('extenuatingenddate')}
                            errormessages={{
                                required: 'common_mandatory_validation',
                            }}>
```

---

## ADA COMPLIANT PATTERN (date) from app\src\Pages\ViewAndMaintain\TRA\AddExtenuatingDetails\#index.root.jsx
```jsx
<UX
                            model="extenuatingDetailsViewModel.extensionDT"
                            type="date"
                            id="txtExtensionDate"
                            monthDropdown
                            yearDropdown
                            required
                            minDate="today"
                            labelKey="lblextensiondate"
                            aria-describedby="extensiondate-error"
                            labelSubstituteText={labelErrors.translate('extensiondate')}
                            errormessages={{
                                required: 'common_mandatory_validation',
                            }}>
```

---

## ADA COMPLIANT PATTERN (date) from app\src\Pages\ViewAndMaintain\TRA\AddSemesterDetails\#index.root.jsx
```jsx
<UX
                                    type="date"
                                    labelKey="semstrtdt"
                                    monthDropdown
                                    yearDropdown
                                    required
                                    model="semesterDetailsViewModel.semesterStartDT"
                                    aria-describedby="semstrtdt-error"
                                    labelSubstituteText={labelErrors.translate('semstrtdt')}
                                    errormessages={{
                                        required: 'common_mandatory_validation',
                                    }}>
```

---

## ADA COMPLIANT PATTERN (date) from app\src\Pages\ViewAndMaintain\TRA\AddSemesterDetails\#index.root.jsx
```jsx
<UX
                                    type="date"
                                    monthDropdown
                                    yearDropdown
                                    labelKey="semeddt"
                                    required
                                    validationRules={`DateComparisonValidator:${AppContext.model.getValue(
                                        'semesterDetailsViewModel.semesterStartDT',
                                    )}`}
                                    aria-describedby="semeddt-error"
                                    labelSubstituteText={labelErrors.translate('semeddt')}
                                    errormessages={{
                                        required: 'common_mandatory_validation',
                                        DateComparisonValidator: 'strtdterrmsg',
                                    }}
                                    model="semesterDetailsViewModel.semesterEndDT">
```

---

## ADA COMPLIANT PATTERN (date) from app\src\Pages\ViewAndMaintain\TRA\AddTAAPetitionEmployerInfo\#index.root.jsx
```jsx
<UX
                                    type="date"
                                    monthDropdown
                                    yearDropdown
                                    id="fileDate"
                                    maxDate={Lift.Sugar.Date.create(getCurrentDate())}
                                    aria-describedby="fileDate-error"
                                    labelSubstituteText={labelErrors.translate('filedtlbl')}
                                    errormessages={{
                                        required: 'common_mandatory_validation',
                                    }}
                                    labelKey="filedtlbl"
                                    model="tAAPetitionViewModel.fileDT"
                                    required>
```

---

## ADA COMPLIANT PATTERN (date) from app\src\Pages\ViewAndMaintain\TRA\AddTAAPetitionEmployerInfo\#index.root.jsx
```jsx
<UX
                                    type="date"
                                    monthDropdown
                                    yearDropdown
                                    id="certDate"
                                    maxDate={Lift.Sugar.Date.create(getCurrentDate())}
                                    aria-describedby="certDate-error"
                                    labelSubstituteText={labelErrors.translate('certdtlbl')}
                                    errormessages={{
                                        required: 'common_mandatory_validation',
                                    }}
                                    labelKey="certdtlbl"
                                    model="tAAPetitionViewModel.certificationDT"
                                    required>
```

---

## ADA COMPLIANT PATTERN (date) from app\src\Pages\ViewAndMaintain\TRA\AddTAAPetitionEmployerInfo\#index.root.jsx
```jsx
<UX
                                    type="date"
                                    monthDropdown
                                    yearDropdown
                                    id="impactDate"
                                    maxDate={Lift.Sugar.Date.create(getCurrentDate())}
                                    aria-describedby="impactDate-error"
                                    labelSubstituteText={labelErrors.translate('impdtlbl')}
                                    errormessages={{
                                        required: 'common_mandatory_validation',
                                    }}
                                    labelKey="impdtlbl"
                                    model="tAAPetitionViewModel.impactDT"
                                    required>
```

---

## ADA COMPLIANT PATTERN (date) from app\src\Pages\ViewAndMaintain\TRA\AddTAAPetitionEmployerInfo\#index.root.jsx
```jsx
<UX
                                    type="date"
                                    monthDropdown
                                    yearDropdown
                                    id="expDate"
                                    labelKey="expdtlbl"
                                    model="tAAPetitionViewModel.expirationDT"
                                    required
                                    aria-describedby="expDate-error"
                                    labelSubstituteText={labelErrors.translate('expdtlbl')}
                                    errormessages={{
                                        required: 'common_mandatory_validation',
                                    }}>
```

---

## ADA COMPLIANT PATTERN (date) from app\src\Pages\ViewAndMaintain\TRA\AddTAAPetitionEmployerInfo\#index.root.jsx
```jsx
<UX
                                    type="date"
                                    monthDropdown
                                    yearDropdown
                                    id="terminationDate"
                                    labelKey="termdtlbl"
                                    model="tAAPetitionViewModel.terminationDT"
                                    aria-describedby="terminationDate-error"
                                    labelSubstituteText={labelErrors.translate('termdtlbl')}
                                    errormessages={{
                                        required: 'common_mandatory_validation',
                                    }}
                                    required>
```

---

## ADA COMPLIANT PATTERN (date) from app\src\Pages\ViewAndMaintain\TRA\AddWaiverDetails\#index.root.jsx
```jsx
<UX
                                        className="pr-4"
                                        type="date"
                                        id="lblTranStrtDate"
                                        aria-labelledby="TaaAprvd lblTranStrtDate"
                                        labelKey="lblTranStrtDate"
                                        ariaLabelText={Util.getLabelValue('lblTranStrtDate')}
                                        model="waiverDetailsViewModel.trainingStartDate">
```

---

## ADA COMPLIANT PATTERN (date) from app\src\Pages\RTAA\AddReEmployment\#index.root.jsx
```jsx
<UX
                            type="date"
                            labelKey="FrstDayWrkdDt"
                            disabled={
                                AppContext.model.getValue('claimantRTAAflag') &&
                                Lift.Application.Security.getProfile().userTP ===
                                Lift.Application.AppConstants.claimant
                            }
                            monthDropdown
                            yearDropdown
                            maxDate={Lift.Sugar.Date.create(getCurrentDate())}
                            required
                            aria-required="true"
                            model="rTAAEmploymentDetailViewModel.fstDayWrkd"
                            errormessages={{
                                required: 'common_mandatory_validation',
                            }}
                            labelSubstituteText={labelErrors.translate('FrstDayWrkdDt')}>
```

---

## ADA COMPLIANT PATTERN (date) from app\src\Pages\Revenue\Workflow\WOTCManualVerificationTPA\#Index.root.jsx
```jsx
<UX
                                type="date"
                                ariaLabelText="TPA End Date"
                                minDate={setMinValForEndDt(
                                    AppContext.model.getValue('WotcEmployerModel.wotcTpaStartdt'),
                                )}
                                model="workflowTPAResolutionModel.wotcTpaEnddt"
                                labelKey="workflowtpaenddt"
                                disabled={
                                    isReadonly ||
                                    isUIEmpr ||
                                    AppContext.model.getValue(
                                        'workflowTPAResolutionModel.statusCd',
                                    ) === 'CLSD' ||
                                    AppContext.model.getValue(
                                        'workflowTPAResolutionModel.statusCd',
                                    ) === 'Closed' ||
                                    AppContext.model.getValue(
                                        'workflowTPAResolutionModel.status',
                                    ) === 'DEND' ||
                                    secureComp
                                }>
```

---

## ADA COMPLIANT PATTERN (date) from app\src\Pages\Revenue\Payments\ViewPayment\NineFourtySearchResults\#Index.root.jsx
```jsx
<UX
                                            id="liadt"
                                            model="searchresultmodel.liabilityDt"
                                            type="date" ariaLabelText="Liability Date"
                                            monthDropdown="true"
                                            yearDropdown="true"
                                            disabled={AppContext.model.getValue('editableField') !== true}
                                            showIf={
                                                Lift.Application.Security.getProfile().userTP ===
                                                Lift.Application.AppConstants.staff
                                            }>
```

---

## ADA COMPLIANT PATTERN (date) from app\src\Pages\Revenue\Payments\ViewPayment\NineFourtySearchResults\#Index.root.jsx
```jsx
<UX
                                            id="inactdate"
                                            model="searchresultmodel.inactivationDt"
                                            type="date" ariaLabelText="Inactivation Date"
                                            monthDropdown="true"
                                            yearDropdown="true"
                                            disabled={AppContext.model.getValue('editableField') !== true}
                                            showIf={
                                                Lift.Application.Security.getProfile().userTP ===
                                                Lift.Application.AppConstants.staff
                                            }>
```