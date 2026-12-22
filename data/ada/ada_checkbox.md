# ADA examples for Lift <UX type="checkbox">

---

## ADA FIX (checkbox) from app/src/Pages/EligiblityMonetaryIssues/IssueDetails/SelectRationale/SelectRationale.jsx
BEFORE:
```jsx
    };

    checkboxTemplate = (col, row, index, text) => {
        return (
            <UX
                type="checkbox"
                model={`rationaleDetails.earningWeeks[${row.$id - defaultCount}].removeWeek`}
                ariaLabelText={`select row ${row.$id - defaultCount + 2}`}
            />
        );
    };
    dataTableComplete = {
        pagination: {
            options: {
```
AFTER (ADA compliant):
```jsx
    };

    checkboxTemplate = (col, row, index, text) => {
        return (
            <UX
                type="checkbox"
                id={`removeWeek_${index}`}
                model={`rationaleDetails.earningWeeks[${index}].removeWeek`}
                ariaLabelText={`select row ${index + 2}`}
            />
        );
    };
    dataTableComplete = {
        pagination: {
            options: {
```

---

## ADA FIX (checkbox) from app/src/Pages/MoahrConsolidation/ProcessMoahrConsolidationRequest/#index.root.jsx
BEFORE:
```jsx
    }, []);
    const selectChkbox = (index, rowData) => {
        const items = AppContext.model.getValue('applTempInfo') || [];
        const arrIndex = items.findIndex(x => x.issueID === rowData.issueID);
        return (
            <UX
                id={`row_${rowData.$id}`} ariaLabelText={Util.getLabelValue('action')} type="checkbox" model={`applTempInfo[${arrIndex}].isSelected`}></UX>
        );
    };

    const additionalIssueChkbox = (index, rowData) => {
        const issues = AppContext.model.getValue('additionalOpenIssues') || [];
        const arrIndex = issues.findIndex(x => x.issueID === rowData.issueID); return (
            <UX id={`additional_row_${rowData.$id}`} ariaLabelText={Util.getLabelValue('action')} type="checkbox" model={`additionalOpenIssues[${arrIndex}].isSelected`}></UX>
        );
    };
    const emprIdPopulate = (_index, rowData) => {
        return (
            <UX id={`emprAcctID_${rowData.$id}`} className="mb-0" type="para">
                {isNUllOrUndefined(rowData.emprAcctID) ? rowData.emprAcctID : Util.getLabelValue('notavailble')}
```
AFTER (ADA compliant):
```jsx
    }, []);
    const selectChkbox = (index, rowData) => {
        const items = AppContext.model.getValue('applTempInfo') || [];
        const arrIndex = items.findIndex(x => x.issueID === rowData.issueID);
        return (
            <UX
                id={`row_${rowData.$id}`} ariaLabelText={Util.getLabelValue('action')} type="checkbox" model={`applTempInfo[${arrIndex}].isSelected`} disabled={AppContext.model.getValue('rowData.StatusCd') === appConstants.workflowstatus.closed}></UX>
        );
    };

    const additionalIssueChkbox = (index, rowData) => {
        const issues = AppContext.model.getValue('additionalOpenIssues') || [];
        const arrIndex = issues.findIndex(x => x.issueID === rowData.issueID); return (
            <UX id={`additional_row_${rowData.$id}`} ariaLabelText={Util.getLabelValue('action')} type="checkbox" model={`additionalOpenIssues[${arrIndex}].isSelected`} disabled={AppContext.model.getValue('rowData.StatusCd') === appConstants.workflowstatus.closed}></UX>
        );
    };
    const emprIdPopulate = (_index, rowData) => {
        return (
            <UX id={`emprAcctID_${rowData.$id}`} className="mb-0" type="para">
                {isNUllOrUndefined(rowData.emprAcctID) ? rowData.emprAcctID : Util.getLabelValue('notavailble')}
```

---

## ADA FIX (checkbox) from app/src/Pages/Revenue/Appeals/NewAppeal/MoahrConsolidation/#index.root.jsx
BEFORE:
```jsx
            throw error;
        } finally {
            AppContext.model.setValue('showSpinner', false);
        }
    };

    const renderAppealCheckbox = (_colData, rowData) => {
        const records = AppContext.model.getValue('appealconsolidationrecord') || [];
        const rowDataIndex = records.findIndex((record) => record.$id === rowData.$id);
        const isLocked = !!records[rowDataIndex]?.isLocked;

        return (
```
AFTER (ADA compliant):
```jsx
            throw error;
        } finally {
            AppContext.model.setValue('showSpinner', false);
        }
    };

    const renderTaxAppealCheckbox = (_colData, rowData) => {
        const records = AppContext.model.getValue('appealconsolidationtaxrecord') || [];
        const rowDataIndex = records.findIndex((record) => record.$id === rowData.$id);
        const isLocked = !!records[rowDataIndex]?.isLocked;

        return (
            <UX
                id={`appealChk_${rowDataIndex}`}
                type="checkbox"
                ariaLabelText={`Select ${rowData.IssueId || 'row'}`}
                text=""
                checked={`appealconsolidationtaxrecord[${rowDataIndex}].isSelected`}
                model={`appealconsolidationtaxrecord[${rowDataIndex}].isSelected`}
                disabled={isLocked}
            />
        );
    };

    const renderAppealCheckbox = (_colData, rowData) => {
        const records = AppContext.model.getValue('appealconsolidationrecord') || [];
        const rowDataIndex = records.findIndex((record) => record.$id === rowData.$id);
        const isLocked = !!records[rowDataIndex]?.isLocked;

        return (
```

---

## ADA FIX (checkbox) from app/src/Pages/Advocacy/AdvocateAppealSearch/Index.jsx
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

## ADA FIX (checkbox) from app/src/Pages/OutsideClaimInquiry/#index.root.jsx
BEFORE:
```jsx
        return (
            <UX
                id={`usedld1_${rowData.$id}`}
                type="checkbox"
                labelKey="usedwages"
                model={`wageInformation[${rowData.$id - 1}].qtr2Used`}
                className="checkBoxTextNone"
                wrapperClass="hideCustomLabel"
            />
        );
    };

    const usedIn3 = (colData, rowData, index) => {
        return (
            <UX
                id={`usedld2_${rowData.$id}`}
                type="checkbox"
                labelKey="usedwages"
                model={`wageInformation[${rowData.$id - 1}].qtr3Used`}
                className="checkBoxTextNone"
                wrapperClass="hideCustomLabel"
            />
        );
    };
```
AFTER (ADA compliant):
```jsx
        return (
            <UX
                id={`usedld1_${rowData.$id}`}
                type="checkbox"
                labelKey="usedwages"
                model={`wageInformation[${rowData.$id - 1}].qtr2Used`}
                ariaLabelText={
                    "2nd Qtr 2025  " +
                    ' ' +
                    Util.getLabelValue('usedwages')
                }
                className="checkBoxTextNone"
                wrapperClass="hideCustomLabel"
            />
        );
    };

    const usedIn3 = (colData, rowData, index) => {
        return (
            <UX
                id={`usedld2_${rowData.$id}`}
                type="checkbox"
                labelKey="usedwages"
                ariaLabelText={
                    "1st Qtr 2025  " +
                    ' ' +
                    Util.getLabelValue('usedwages')
                }
                model={`wageInformation[${rowData.$id - 1}].qtr3Used`}
                className="checkBoxTextNone"
                wrapperClass="hideCustomLabel"
            />
        );
    };
```

---

## ADA FIX (checkbox) from app/src/Pages/OutsideClaimInquiry/#index.root.jsx
BEFORE:
```jsx
            <UX
                id={`usedld3_${rowData.$id}`}
                type="checkbox"
                labelKey="usedwages"
                model={`wageInformation[${rowData.$id - 1}].qtr4Used`}
                className="checkBoxTextNone"
                wrapperClass="hideCustomLabel"
            />
        );
    };

    const addEmployer = async () => {
```
AFTER (ADA compliant):
```jsx
            <UX
                id={`usedld3_${rowData.$id}`}
                type="checkbox"
                labelKey="usedwages"
                model={`wageInformation[${rowData.$id - 1}].qtr4Used`}
                className="checkBoxTextNone"
                ariaLabelText={
                    "4th Qtr 2025  " +
                    ' ' +
                    Util.getLabelValue('usedwages')
                }
                wrapperClass="hideCustomLabel"
            />
        );
    };

    const addEmployer = async () => {
```

---

## ADA FIX (checkbox) from app/src/Pages/Advocacy/AdvocacyInvoiceClosed/Index.jsx
BEFORE:
```jsx
        const rowNumber = getTableRowNumber(index, row);
        return (
            <UX
                id={`advocateDetailsViewModel.serviceDetailsViewModels${row.$id}`}
                type="checkbox"
                className="hideCustomLabel"
                labelText={`Accept row ${rowNumber}`}
                ariaLabelText={`Accept row ${rowNumber}`}
                disabled
                trueValue={true}
                falseValue={false}
                model={`advocateDetailsViewModel.serviceDetailsViewModels[${row.$id}].acceptIn`}></UX>
        );
    };
```
AFTER (ADA compliant):
```jsx
        const rowNumber = getTableRowNumber(index, row);
        return (
            <UX
                id={`advocateDetailsViewModel.serviceDetailsViewModels${row.$id}`}
                type="checkbox"
                className="hideCustomLabel"
                labelText={`Accept row ${rowNumber + 1}`}
                ariaLabelText={`Accept row ${rowNumber + 1}`}
                disabled
                trueValue={true}
                falseValue={false}
                model={`advocateDetailsViewModel.serviceDetailsViewModels[${row.$id}].acceptIn`}></UX>
        );
    };
```

---

## ADA FIX (checkbox) from app/src/Pages/Advocacy/AdvocacyInvoiceClosed/Index.jsx
BEFORE:
```jsx
            <UX
                id={`advocateDetailsViewModel.serviceDetailsViewModels.action${row.$id}`}
                type="checkbox"
                trueValue={true}
                falseValue={false}
                className="hideCustomLabel"
                labelText={`Action row ${rowNumber}`}
                ariaLabelText={`Action row ${rowNumber}`}
                disabled
                model={`advocateDetailsViewModel.serviceDetailsViewModels[${row.$id}].actionInn`}></UX>
        );
    };

    const Delete = (index, row) => {
```
AFTER (ADA compliant):
```jsx
            <UX
                id={`advocateDetailsViewModel.serviceDetailsViewModels.action${row.$id}`}
                type="checkbox"
                trueValue={true}
                falseValue={false}
                className="hideCustomLabel"
                labelText={`Action row ${rowNumber + 1}`}
                ariaLabelText={`Action row ${rowNumber + 1}`}
                disabled
                model={`advocateDetailsViewModel.serviceDetailsViewModels[${row.$id}].actionInn`}></UX>
        );
    };

    const Delete = (index, row) => {
```

---

## ADA FIX (checkbox) from app/src/Pages/RTAA/EstablishClaim/#index.root.jsx
BEFORE:
```jsx
                            <UX
                                id="EligibilityCheck"
                                type="checkbox"
                                checkStyle="checkbox"
                                labelKey="checkEligibility"
                                model="benefitRightInfo"
                                change={eligibilityBenefitInfo}
                                trueValue="true"
                                falseValue="false"
                                required
                                labelSubstituteText={LabelErrors.translate('checkEligibility')}
                                errormessages={{ required: 'common_mandatory_validation' }}></UX>
```
AFTER (ADA compliant):
```jsx
                            <UX
                                id="EligibilityCheck"
                                type="checkbox"
                                checkStyle="checkbox"
                                labelKey="checkEligibility"
                                model="benefitRightInfo"
                                aria-haspopup="dialog"
                                change={eligibilityBenefitInfo}
                                trueValue="true"
                                falseValue="false"
                                required
                                labelSubstituteText={LabelErrors.translate('checkEligibility')}
                                errormessages={{ required: 'common_mandatory_validation' }}></UX>
```

---

## ADA FIX (checkbox) from app/src/Pages/Advocacy/AdvocacyInvoiceClosed/Index.jsx
BEFORE:
```jsx
        }
    };



    const Accept = (index, row) => {
        return (
            <UX
                id={`advocateDetailsViewModel.serviceDetailsViewModels${row.$id}`}
                type="checkbox"
                ariaLabelText={`Select row ${row.$id + 1}`}
                disabled
                trueValue={true}
                falseValue={false}
                model={`advocateDetailsViewModel.serviceDetailsViewModels[${row.$id}].acceptIn`}></UX>
        );
    };
```
AFTER (ADA compliant):
```jsx
        }
    };



    const Accept = (index, row) => {
        const rowNumber = getTableRowNumber(index, row);
        return (
            <UX
                id={`advocateDetailsViewModel.serviceDetailsViewModels${row.$id}`}
                type="checkbox"
                className="hideCustomLabel"
                labelText={`Accept row ${rowNumber}`}
                ariaLabelText={`Accept row ${rowNumber}`}
                disabled
                trueValue={true}
                falseValue={false}
                model={`advocateDetailsViewModel.serviceDetailsViewModels[${row.$id}].acceptIn`}></UX>
        );
    };
```

---

## ADA FIX (checkbox) from app/src/Pages/Advocacy/AdvocacyInvoiceClosed/Index.jsx
BEFORE:
```jsx
                type="icon"
            ></UX>
        );
    };

    const Action = (index, row) => {
        return (
            <UX
                id={`advocateDetailsViewModel.serviceDetailsViewModels.action${row.$id}`}
                type="checkbox"
                trueValue={true}
                falseValue={false}
                ariaLabelText={`Select row ${row.$id + 1}`}
                disabled
                model={`advocateDetailsViewModel.serviceDetailsViewModels[${row.$id}].actionInn`}></UX>
        );
    };

    const Delete = (index, row) => {
```
AFTER (ADA compliant):
```jsx
                type="icon"
            ></UX>
        );
    };

    const Action = (index, row) => {
        const rowNumber = getTableRowNumber(index, row);
        return (
            <UX
                id={`advocateDetailsViewModel.serviceDetailsViewModels.action${row.$id}`}
                type="checkbox"
                trueValue={true}
                falseValue={false}
                className="hideCustomLabel"
                labelText={`Action row ${rowNumber}`}
                ariaLabelText={`Action row ${rowNumber}`}
                disabled
                model={`advocateDetailsViewModel.serviceDetailsViewModels[${row.$id}].actionInn`}></UX>
        );
    };

    const Delete = (index, row) => {
```

---

## ADA FIX (checkbox) from app/src/Pages/CrossMatches/WageDetailCrossMatch/#Index.root.jsx
BEFORE:
```jsx
        } else if (column === 'R') {
            return 'Removed';
        } else {
            let indexVal = AppContext.model
                .getValue('wageDetailCrossMatch')
                .findIndex((x) => x.obj.requestID === row.obj.requestID);
            const claimantIdentifier = isEmptyOrUndefined(row.obj.claimantID?.trim())
                ? row.obj.claimantID
                : Util.getLabelValue('notavailble');
            const checkboxLabel = `Fact Finding checkbox, Claimant ID ${claimantIdentifier}`;
            return (
                <UX
                    ariaLabelText={checkboxLabel}
                    aria-label={checkboxLabel}
                    title={checkboxLabel}
                    type="checkbox"
                    text={checkboxLabel}
                    checked={`wageDetailCrossMatch[${indexVal}].isSelected`}
                    model={`wageDetailCrossMatch[${indexVal}].isSelected`}
                />
            );
        }
    };
```
AFTER (ADA compliant):
```jsx
        } else if (column === 'R') {
            return 'Removed';
        } else {
            let indexVal = AppContext.model
                .getValue('wageDetailCrossMatch')
                .findIndex((x) => x.obj.requestID === row.obj.requestID);
            return (
                <UX
                    ariaLabelText={Util.getLabelValue('factFinding')}
                    type="checkbox"
                    text=""
                    checked={`wageDetailCrossMatch[${indexVal}].isSelected`}
                    model={`wageDetailCrossMatch[${indexVal}].isSelected`}
                />
            );
        }
    };
```

---

## ADA FIX (checkbox) from app/src/Pages/Advocacy/AdvocacyInvoice/Index.jsx
BEFORE:
```jsx
    const Action = (index, row) => {
        return (
            <UX
                id={`serviceDetailsSearchAction${row.$id}`}
                type="checkbox"
                labelKey="action"
                ariaLabelText={Util.getLabelValue('SelectAria') + ' ' + row.appealID}
                className="checkboxtable"
                model={`serviceDetailsSearch[${row.$id}].actionInn`}></UX>
        );
    };
    const getFileType = (extension) => {
        const mimeTypes = {
```
AFTER (ADA compliant):
```jsx
    const Action = (index, row) => {
        return (
            <UX
                id={`serviceDetailsSearchAction${row.$id}`}
                type="checkbox"
                labelKey="action"
                ariaLabelText={Util.getLabelValue('action') + ' ' + Util.getLabelValue('SelectAria') + ' ' + row.appealID}
                className="checkboxtable"
                model={`serviceDetailsSearch[${row.$id}].actionInn`}></UX>
        );
    };
    const getFileType = (extension) => {
        const mimeTypes = {
```

---

## ADA FIX (checkbox) from app/src/Pages/Appeal/ScheduleStaffCalender/#index.root.jsx
BEFORE:
```jsx
        if (rowData.rowNumber === '0') {
            return (
                <UX type="section" className="font-weight-bold" sectionType="span">
                    {rowData.monday}
                </UX>
            );
        } else if (rowData.rowNumber === '40') {
            // Select All row
            const selectAllLabel = buildSelectAllCheckboxLabel('Monday', 1, rowData.monday);
            return (
                <UX type="row" className="col-xl-12 col-md-12 col-sm-12 justify-content-center">
                    <UX type="column" className="col-md-2 pl-0">
                        <UX
                            id={`selectmonday_${rowData.$id}`}
                            type="checkbox"
                            trueValue="Y"
                            falseValue="N"
                            ariaLabelText={selectAllLabel}
                            onChange={() => {
                                const checkboxId = `selectmonday_${rowData.$id}`;
                                selectAll(1, rowData);
                                setTimeout(() => {
                                    const checkbox = document.getElementById(checkboxId);
                                    if (checkbox) checkbox.focus();
                                }, 0);
                            }}
                            disabled={rowData.monday === 'H' ? true : false}
                            model={`scheduleCalenderList[${index}].monday`}></UX>
                    </UX>
                    <UX type="column" className="col-md-10 pl-0">
                        <UX
                            type="label"
                            labelKey="S"></UX>
                    </UX>
                </UX>
            );
        } else {
            if (isHearingScheduled === true) {
                return (
                    <UX type="row" className="col-xl-12 col-md-12 col-sm-12 justify-content-center">
                        <UX
                            type="hyperLink"
```
AFTER (ADA compliant):
```jsx
        if (rowData.rowNumber === '0') {
            return (
                <UX type="section" className="font-weight-bold" sectionType="span">
                    {rowData.monday}
                </UX>
            );
        } else {
            if (isHearingScheduled === true) {
                return (
                    <UX type="row" className="col-xl-12 col-md-12 col-sm-12 justify-content-center">
                        <UX
                            type="hyperLink"
```

---

## ADA FIX (checkbox) from app/src/Pages/Appeal/ScheduleStaffCalender/#index.root.jsx
BEFORE:
```jsx
        if (rowData.rowNumber === '0') {
            return (
                <UX type="section" className="font-weight-bold" sectionType="span">
                    {rowData.tuesday}
                </UX>
            );
        } else if (rowData.rowNumber === '40') {
            // Select All row
            const selectAllLabel = buildSelectAllCheckboxLabel('Tuesday', 2, rowData.tuesday);
            return (
                <UX type="row" className="col-xl-12 col-md-12 col-sm-12 justify-content-center">
                    <UX type="column" className="col-md-2 pl-0">
                        <UX
                            id={`selecttuesday_${rowData.$id}`}
                            type="checkbox"
                            ariaLabelText={selectAllLabel}
                            trueValue="Y"
                            falseValue="N"
                            onChange={() => {
                                const checkboxId = `selecttuesday_${rowData.$id}`;
                                selectAll(2, rowData);
                                setTimeout(() => {
                                    const checkbox = document.getElementById(checkboxId);
                                    if (checkbox) checkbox.focus();
                                }, 0);
                            }}
                            disabled={rowData.tuesday === 'H' ? true : false}
                            model={`scheduleCalenderList[${index}].tuesday`}></UX>
                    </UX>
                    <UX type="column" className="col-md-10 pl-0">
                        <UX
                            type="label"
                            labelKey="S"></UX>
                    </UX>
                </UX>
            );
        } else {
            if (isHearingScheduled === true) {
                return (
                    <UX type="row" className="col-xl-12 col-md-12 col-sm-12 justify-content-center">
                        <UX
                            type="hyperLink"
```
AFTER (ADA compliant):
```jsx
        if (rowData.rowNumber === '0') {
            return (
                <UX type="section" className="font-weight-bold" sectionType="span">
                    {rowData.tuesday}
                </UX>
            );
        } else {
            if (isHearingScheduled === true) {
                return (
                    <UX type="row" className="col-xl-12 col-md-12 col-sm-12 justify-content-center">
                        <UX
                            type="hyperLink"
```

---

## ADA FIX (checkbox) from app/src/Pages/Appeal/ScheduleStaffCalender/#index.root.jsx
BEFORE:
```jsx
        if (rowData.rowNumber === '0') {
            return (
                <UX type="section" className="font-weight-bold" sectionType="span">
                    {rowData.friday}
                </UX>
            );
        } else if (rowData.rowNumber === '40') {
            // Select All row
            const selectAllLabel = buildSelectAllCheckboxLabel('Friday', 5, rowData.friday);
            return (
                <UX type="row" className="col-xl-12 col-md-12 col-sm-12 justify-content-center">
                    <UX type="column" className="col-md-2 pl-0">
                        <UX
                            id={`selectfriday_${rowData.$id}`}
                            type="checkbox"
                            ariaLabelText={selectAllLabel}
                            trueValue="Y"
                            falseValue="N"
                            onChange={() => {
                                const checkboxId = `selectfriday_${rowData.$id}`;
                                selectAll(5, rowData);
                                setTimeout(() => {
                                    const checkbox = document.getElementById(checkboxId);
                                    if (checkbox) checkbox.focus();
                                }, 0);
                            }}
                            disabled={rowData.friday === 'H' ? true : false}
                            model={`scheduleCalenderList[${index}].friday`}></UX>
                    </UX>
                    <UX type="column" className="col-md-10 pl-0">
                        <UX
                            type="label"
                            labelKey="S"></UX>
                    </UX>
                </UX>
            );
        } else {
            if (isHearingScheduled === true) {
                return (
                    <UX type="row" className="col-xl-12 col-md-12 col-sm-12 justify-content-center">
                        <UX
                            type="hyperLink"
```
AFTER (ADA compliant):
```jsx
        if (rowData.rowNumber === '0') {
            return (
                <UX type="section" className="font-weight-bold" sectionType="span">
                    {rowData.friday}
                </UX>
            );
        } else {
            if (isHearingScheduled === true) {
                return (
                    <UX type="row" className="col-xl-12 col-md-12 col-sm-12 justify-content-center">
                        <UX
                            type="hyperLink"
```

---

## ADA FIX (checkbox) from app/src/Pages/OutsideClaimInquiry/#index.root.jsx
BEFORE:
```jsx
                    NegativeNumberValidator: 'wagesCannotBeNegative',
                }}
                wrapperClass="hideCustomLabel"
            />
        );
    };

    const excludeCol = (colData, rowData, index) => {
        return (
            <UX
                id={`exld_${rowData.$id}`}
                type="checkbox"
                labelKey="excludecalculation"
                model={`wageInformation[${rowData.$id - 1}].excludeFromCalculation`}
                ariaLabelText={Util.getLabelValue('excludelbl')}
                className="checkBoxTextNone"
                wrapperClass="hideCustomLabel"
            />
        );
    };

    const usedIn1 = (colData, rowData, index) => {
        return (
            <UX
                id={`usedld_${rowData.$id}`}
                type="checkbox"
                labelKey="usedwages"
```
AFTER (ADA compliant):
```jsx
                    NegativeNumberValidator: 'wagesCannotBeNegative',
                }}
                wrapperClass="hideCustomLabel"
            />
        );
    };
 
    const excludeCol = (colData, rowData, index) => {
        return (
            <UX
                id={`exld_${rowData.$id}`}
                type="checkbox"
                labelKey="excludelbl"
                model={`wageInformation[${rowData.$id - 1}].excludeFromCalculation`}
                className="checkBoxTextNone"
                wrapperClass="hideCustomLabel"
            />
        );
    };
 
    const usedIn1 = (colData, rowData, index) => {
        return (
            <UX
                id={`usedld_${rowData.$id}`}
                type="checkbox"
                labelKey="usedwages"
```

---

## ADA FIX (checkbox) from app/src/Pages/Appeal/ScheduleStaffCalender/#index.root.jsx
BEFORE:
```jsx
        if (rowData.rowNumber === '0') {
            return (
                <UX type="section" className="font-weight-bold" sectionType="span">
                    {rowData.monday}
                </UX>
            );
        } else {
            if (isHearingScheduled === true) {
                return (
                    <UX type="row" className="col-xl-12 col-md-12 col-sm-12 justify-content-center">
                        <UX
                            type="hyperLink"
```
AFTER (ADA compliant):
```jsx
        if (rowData.rowNumber === '0') {
            return (
                <UX type="section" className="font-weight-bold" sectionType="span">
                    {rowData.monday}
                </UX>
            );
        } else if (rowData.rowNumber === '40') {
            // Select All row
            const selectAllLabel = buildSelectAllCheckboxLabel('Monday', 1, rowData.monday);
            return (
                <UX type="row" className="col-xl-12 col-md-12 col-sm-12 justify-content-center">
                    <UX type="column" className="col-md-2 pl-0">
                        <UX
                            id={`selectmonday_${rowData.$id}`}
                            type="checkbox"
                            trueValue="Y"
                            falseValue="N"
                            ariaLabelText={selectAllLabel}
                            onChange={() => {
                                const checkboxId = `selectmonday_${rowData.$id}`;
                                selectAll(1, rowData);
                                setTimeout(() => {
                                    const checkbox = document.getElementById(checkboxId);
                                    if (checkbox) checkbox.focus();
                                }, 0);
                            }}
                            disabled={rowData.monday === 'H' ? true : false}
                            model={`scheduleCalenderList[${index}].monday`}></UX>
                    </UX>
                    <UX type="column" className="col-md-10 pl-0">
                        <UX
                            type="label"
                            labelKey="S"></UX>
                    </UX>
                </UX>
            );
        } else {
            if (isHearingScheduled === true) {
                return (
                    <UX type="row" className="col-xl-12 col-md-12 col-sm-12 justify-content-center">
                        <UX
                            type="hyperLink"
```

---

## ADA FIX (checkbox) from app/src/Pages/Appeal/ScheduleStaffCalender/#index.root.jsx
BEFORE:
```jsx
        if (rowData.rowNumber === '0') {
            return (
                <UX type="section" className="font-weight-bold" sectionType="span">
                    {rowData.tuesday}
                </UX>
            );
        } else {
            if (isHearingScheduled === true) {
                return (
                    <UX type="row" className="col-xl-12 col-md-12 col-sm-12 justify-content-center">
                        <UX
                            type="hyperLink"
```
AFTER (ADA compliant):
```jsx
        if (rowData.rowNumber === '0') {
            return (
                <UX type="section" className="font-weight-bold" sectionType="span">
                    {rowData.tuesday}
                </UX>
            );
        } else if (rowData.rowNumber === '40') {
            // Select All row
            const selectAllLabel = buildSelectAllCheckboxLabel('Tuesday', 2, rowData.tuesday);
            return (
                <UX type="row" className="col-xl-12 col-md-12 col-sm-12 justify-content-center">
                    <UX type="column" className="col-md-2 pl-0">
                        <UX
                            id={`selecttuesday_${rowData.$id}`}
                            type="checkbox"
                            ariaLabelText={selectAllLabel}
                            trueValue="Y"
                            falseValue="N"
                            onChange={() => {
                                const checkboxId = `selecttuesday_${rowData.$id}`;
                                selectAll(2, rowData);
                                setTimeout(() => {
                                    const checkbox = document.getElementById(checkboxId);
                                    if (checkbox) checkbox.focus();
                                }, 0);
                            }}
                            disabled={rowData.tuesday === 'H' ? true : false}
                            model={`scheduleCalenderList[${index}].tuesday`}></UX>
                    </UX>
                    <UX type="column" className="col-md-10 pl-0">
                        <UX
                            type="label"
                            labelKey="S"></UX>
                    </UX>
                </UX>
            );
        } else {
            if (isHearingScheduled === true) {
                return (
                    <UX type="row" className="col-xl-12 col-md-12 col-sm-12 justify-content-center">
                        <UX
                            type="hyperLink"
```

---

## ADA FIX (checkbox) from app/src/Pages/Appeal/ScheduleStaffCalender/#index.root.jsx
BEFORE:
```jsx
        if (rowData.rowNumber === '0') {
            return (
                <UX type="section" className="font-weight-bold" sectionType="span">
                    {rowData.friday}
                </UX>
            );
        } else {
            if (isHearingScheduled === true) {
                return (
                    <UX type="row" className="col-xl-12 col-md-12 col-sm-12 justify-content-center">
                        <UX
                            type="hyperLink"
```
AFTER (ADA compliant):
```jsx
        if (rowData.rowNumber === '0') {
            return (
                <UX type="section" className="font-weight-bold" sectionType="span">
                    {rowData.friday}
                </UX>
            );
        } else if (rowData.rowNumber === '40') {
            // Select All row
            const selectAllLabel = buildSelectAllCheckboxLabel('Friday', 5, rowData.friday);
            return (
                <UX type="row" className="col-xl-12 col-md-12 col-sm-12 justify-content-center">
                    <UX type="column" className="col-md-2 pl-0">
                        <UX
                            id={`selectfriday_${rowData.$id}`}
                            type="checkbox"
                            ariaLabelText={selectAllLabel}
                            trueValue="Y"
                            falseValue="N"
                            onChange={() => {
                                const checkboxId = `selectfriday_${rowData.$id}`;
                                selectAll(5, rowData);
                                setTimeout(() => {
                                    const checkbox = document.getElementById(checkboxId);
                                    if (checkbox) checkbox.focus();
                                }, 0);
                            }}
                            disabled={rowData.friday === 'H' ? true : false}
                            model={`scheduleCalenderList[${index}].friday`}></UX>
                    </UX>
                    <UX type="column" className="col-md-10 pl-0">
                        <UX
                            type="label"
                            labelKey="S"></UX>
                    </UX>
                </UX>
            );
        } else {
            if (isHearingScheduled === true) {
                return (
                    <UX type="row" className="col-xl-12 col-md-12 col-sm-12 justify-content-center">
                        <UX
                            type="hyperLink"
```

---

## ADA FIX (checkbox) from app/src/Pages/EligiblityMonetaryIssues/IssueDetails/MonetaryProtestIssue/ProtestReviewConfirmation/Index.jsx
BEFORE:
```jsx
                <UX type="row" className="col-lg-12">
                    <UX type="column" className="col-lg-12">
                        <UX type="row" className="checkBoxTextAlign">
                            <UX
                                type="checkbox"
                                labelKey="checkbx"
                                ariaLabelText="I certify I have reviewed all of the above information prior to issuing this determination."
                                required
                                model="certified"
                                change={noteReset}
                                errormessages={{ required: 'common_mandatory_validation' }}
                                labelSubstituteText={LabelErrors.translate('checkbx')}
                            />
```
AFTER (ADA compliant):
```jsx
                <UX type="row" className="col-lg-12">
                    <UX type="column" className="col-lg-12">
                        <UX type="row" className="checkBoxTextAlign">
                            <UX
                                type="checkbox"
                                labelKey="checkbx"
                                required
                                model="certified"
                                change={noteReset}
                                errormessages={{ required: 'common_mandatory_validation' }}
                                labelSubstituteText={LabelErrors.translate('checkbx')}
                            />
```

---

## ADA FIX (checkbox) from app/src/Pages/InsideClaimInquiry/#index.root.jsx
BEFORE:
```jsx
            ? `${claimantNameText}`
            : '';
        return (
            <UX
                id={`exld_${rowData.$id}`}
                type="checkbox"
                labelKey="excludecalculation"
                model={`monetarydata[${index}].excludeFromCalculation`}
                ariaLabelText={ariaLabelText}
                className="checkBoxTextNone"
            />
        );
    };

    const addEmployer = async () => {
```
AFTER (ADA compliant):
```jsx
            ? `${claimantNameText}`
            : '';
        return (
            <UX
                id={`exld_${rowData.$id}`}
                type="checkbox"
                model={`monetarydata[${index}].excludeFromCalculation`}
                ariaLabelText={appConstants.exclude + " " + ariaLabelText}
                className="checkBoxTextNone"
            />
        );
    };

    const addEmployer = async () => {
```

---

## ADA FIX (checkbox) from app/src/Pages/ViewAndMaintain/TRA/GeneralInformationScreen/#index.root.jsx
BEFORE:
```jsx
        return isEmptyOrUndefined(rowData.empUnitID) ? rowData.empUnitID : Util.getLabelValue('notavailble');
    };

    const deleteData = (colData, rowData, index) => {
        const unassignedRoles = AppContext.model.getValue('certifiedEmpViewModels');
        const correctIndex = unassignedRoles.map((role) => role.$id).indexOf(rowData.$id);
        return (
            <UX
                id={`certifiedEmpViewModels_${rowData.$id}`}
                type="checkbox"
                ariaLabelText="deleteheader"
                model={`certifiedEmpViewModels[${correctIndex}].checkedIn`}
                trueValue={true}
                falseValue={false}></UX>
        );
    };
    const isSelected = AppContext.model
```
AFTER (ADA compliant):
```jsx
        return isEmptyOrUndefined(rowData.empUnitID) ? rowData.empUnitID : Util.getLabelValue('notavailble');
    };

    const deleteData = (colData, rowData, index) => {
        const unassignedRoles = AppContext.model.getValue('certifiedEmpViewModels');
        const correctIndex = unassignedRoles.map((role) => role.$id).indexOf(rowData.$id);
        const empname = isEmptyOrUndefined(rowData.emprNA) ? rowData.emprNA : '';
        return (
            <UX
                id={`certifiedEmpViewModels_${rowData.$id}`}
                type="checkbox"
                ariaLabelText={Util.getLabelValue("deleteheader") + ' ' + empname}
                model={`certifiedEmpViewModels[${correctIndex}].checkedIn`}
                trueValue={true}
                falseValue={false}></UX>
        );
    };
    const isSelected = AppContext.model
```

---

## ADA FIX (checkbox) from app/src/Pages/EligiblityMonetaryIssues/IssueSummary/WageLimitationsScreen/WageLimitationsScreen.jsx
BEFORE:
```jsx

    RenderWageExclusionCheckBox = (colData, rowData, index) => {
        return (
            <UX
                id={`q${rowData}ExclWagesSelected`}
                type="checkbox"
                ariaLabelText={`Quarter${rowData} wages to be excluded`}
                model={`wageDetailsViewModel[0].q${rowData}ExclWagesSelected`}
                trueValue={true}
                falseValue={false}
            >
            </UX>
        );
```
AFTER (ADA compliant):
```jsx

    RenderWageExclusionCheckBox = (colData, rowData, index) => {
        return (
            <UX
                id={`q${rowData}ExclWagesSelected`}
                type="checkbox"
                model={`wageDetailsViewModel[0].q${rowData}ExclWagesSelected`}
                trueValue={true}
                falseValue={false}
            >
            </UX>
        );
```

---

## ADA FIX (checkbox) from app/src/Pages/EligiblityMonetaryIssues/IssueSummary/WageLimitationsScreen/WageLimitationsScreen.jsx
BEFORE:
```jsx

    RenderWageExclusionCheckBox = (colData, rowData, index) => {
        return (
            <UX
                id={`q${rowData}ExclWagesSelected`}
                type="checkbox"
                model={`wageDetailsViewModel[0].q${rowData}ExclWagesSelected`}
                trueValue={true}
                falseValue={false}
            >
            </UX>
        );
```
AFTER (ADA compliant):
```jsx

    RenderWageExclusionCheckBox = (colData, rowData, index) => {
        return (
            <UX
                id={`q${rowData}ExclWagesSelected`}
                type="checkbox"
                ariaLabelText={`Quarter${rowData} wages to be excluded`}
                model={`wageDetailsViewModel[0].q${rowData}ExclWagesSelected`}
                trueValue={true}
                falseValue={false}
            >
            </UX>
        );
```

---

## ADA FIX (checkbox) from app/src/Pages/DUA/IdentifyAffectedEmployment/#index.root.jsx
BEFORE:
```jsx
                            className="ux-error-msg error-message-top"
                            id="fieldError"
                            showIf={AppContext.model.getValue('isInvalid')}
                            symbol="error"
                            type="fieldError"
                            labelKey="requiredField"></UX>
                        <p id="describeid" className="sr-only" aria-hidden="true">Group start</p>
                        <UX

                            type="checkboxGroup"
                            labelKey="employersidentifiedpara"

                        >
                            <UX type="section" sectionType="div" id="countycheckboxgroupid" role="group" aria-describedby="describeid">
                                {AppContext.model.getValue('duaEffectedEmployerViewModel')?.map((item, index) => (
                                    <UX
                                        id={`duaEffectedEmployerViewModel[${index}].claimEmprID`}
                                        type="checkbox"
                                        text={item.emprNA}
                                        ariaLabelText={item.emprNA}
```
AFTER (ADA compliant):
```jsx
                            className="ux-error-msg error-message-top"
                            id="fieldError"
                            showIf={AppContext.model.getValue('isInvalid')}
                            symbol="error"
                            type="fieldError"
                            labelKey="requiredField"></UX>
                        <p id="describeid" className="sr-only" >{Util.getLabelValue('groupof') + ' ' + AppContext.model.getValue('duaEffectedEmployerViewModel')?.length + ' ' + Util.getLabelValue('checkbox')}</p>
                        <UX

                            type="checkboxGroup"
                            labelKey="employersidentifiedpara"
                          
                            >
                            <div role="group" aria-describedby="describeid">
                                {AppContext.model.getValue('duaEffectedEmployerViewModel')?.map((item, index) => (
                                    <UX
                                        id={`duaEffectedEmployerViewModel[${index}].claimEmprID`}
                                        type="checkbox"
                                        text={item.emprNA}
                                        ariaLabelText={item.emprNA}
```

---

## ADA FIX (checkbox) from app/src/Pages/BenefitModule/MultiClaimantFactFindingSummary/MultiClaimantFactFindingSummary.jsx
BEFORE:
```jsx
            </UX>
        </UX>
    );

    selectChkbox = (index, row) => (
        <UX
            type="checkbox"
            labelText={`${Util.getLabelValue('defaultselect')} ${Util.getLabelValue('from')} ${row.userName}`}
            className="pl-4 hideCustomLabel"
            model={`selectChkbox.selectedRow`} />
    );

    getFFRecpientCodes = async () => {
        const SourceCD = Lift.Helper.getRefTableData('FF_RECIPIENT_CODES');
        if (SourceCD) {
            const SourceCDResultsData = SourceCD.filter(
                (e) =>
                    e.code !== appConstant.ADDR &&
```
AFTER (ADA compliant):
```jsx
            </UX>
        </UX>
    );

    selectChkbox = (index, row) => (
        <UX
            id={`selectNote_${row.$id}`}
            type="checkboxGroup"
            labelKey={`${row.userName}`}
            className="pl-4 legendRemove"
            model={`notesummarytable.selectedRow`}>
            <UX
                ariaLabelText={`${Util.getLabelValue('defaultselect')} ${Util.getLabelValue('from')} ${row.userName}`}
                type="checkbox"
                value={row} />
        </UX>
    );

    selectAllNotesCheckbox = () => {
        const notesData = AppContext.model.getValue('notesummarytable') || [];
        const selectedRow = AppContext.model.getValue('notesummarytable.selectedRow') || [];
        const allSelected = notesData.length > 0 && notesData.length === selectedRow.length;

        if (allSelected) {
            AppContext.model.setValue('notesummarytable.selectedRow', []);
        } else {
            AppContext.model.setValue('notesummarytable.selectedRow', [...notesData]);
        }
    };

    getFFRecpientCodes = async () => {
        const SourceCD = Lift.Helper.getRefTableData('FF_RECIPIENT_CODES');
        if (SourceCD) {
            const SourceCDResultsData = SourceCD.filter(
                (e) =>
                    e.code !== appConstant.ADDR &&
```

---

## ADA FIX (checkbox) from app/src/Pages/CrossMatches/WageDetailCrossMatch/#Index.root.jsx
BEFORE:
```jsx
        } else if (column === 'R') {
            return 'Removed';
        } else {
            let indexVal = AppContext.model
                .getValue('wageDetailCrossMatch')
                .findIndex((x) => x.obj.requestID === row.obj.requestID);
            return (
                <UX
                    ariaLabelText={Util.getLabelValue('factFinding')}
                    type="checkbox"
                    text=""
                    checked={`wageDetailCrossMatch[${indexVal}].isSelected`}
                    model={`wageDetailCrossMatch[${indexVal}].isSelected`}
                />
            );
        }
    };
```
AFTER (ADA compliant):
```jsx
        } else if (column === 'R') {
            return 'Removed';
        } else {
            let indexVal = AppContext.model
                .getValue('wageDetailCrossMatch')
                .findIndex((x) => x.obj.requestID === row.obj.requestID);
            const claimantIdentifier = isEmptyOrUndefined(row.obj.claimantID?.trim())
                ? row.obj.claimantID
                : Util.getLabelValue('notavailble');
            const checkboxLabel = `Fact Finding checkbox, Claimant ID ${claimantIdentifier}`;
            return (
                <UX
                    ariaLabelText={checkboxLabel}
                    title={checkboxLabel}
                    type="checkbox"
                    text={checkboxLabel}
                    checked={`wageDetailCrossMatch[${indexVal}].isSelected`}
                    model={`wageDetailCrossMatch[${indexVal}].isSelected`}
                />
            );
        }
    };
```

---

## ADA FIX (checkbox) from app/src/Pages/Correspondence/ManageCorrespondence/#index.root.jsx
BEFORE:
```jsx
            return "Last 6 Months";
        else
            return key
    }

    const getBucketList = (keys, item) => {
        return keys.doc_count > 0 ? (
            <UX type="section" sectionType="div">
                <UX
                    id={keys.key.replace(/\s+/g, '').trim()}
                    text={`${keys.key === "D" ? "Last Day" : textData(keys.key)} (${keys.doc_count})`}
                    type="checkbox"
                    change={filterRecordsBasedOnCheckBox}
                    value={`${item.categoryName}:${keys.key}`}></UX>
            </UX>
        ) : (
            <UX type="section" sectionType="div" className="hidden">
```
AFTER (ADA compliant):
```jsx
            return "Last 6 Months";
        else
            return key
    }

    const getBucketList = (keys, item) => {
        const checkboxLabel = `${keys.key === "D" ? "Last Day" : textData(keys.key)} (${keys.doc_count})`;
        return keys.doc_count > 0 ? (
            <UX type="section" sectionType="div">
                <UX
                    id={keys.key.replace(/\s+/g, '').trim()}
                    text={checkboxLabel}
                    ariaLabelText={checkboxLabel}
                    type="checkbox"
                    change={filterRecordsBasedOnCheckBox}
                    value={`${item.categoryName}:${keys.key}`}></UX>
            </UX>
        ) : (
            <UX type="section" sectionType="div" className="hidden">
```

---

## ADA FIX (checkbox) from app/src/Pages/Advocacy/AdvocateAppealSearch/Index.jsx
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

## ADA FIX (checkbox) from app/src/Pages/ViewAndMaintain/TRA/AddTAAPetition-Non-ColoradoEmployerInformation/#index.root.jsx
BEFORE:
```jsx
        return (
            <UX
                id={`rtaaeligData_${rowIndex}`}
                type="checkbox"
                model={`selectedPetitionPotentialClmtViewModels[${rowIndex}].rtaaEligIn`}
                trueValue={'Y'}
                falseValue={'N'}></UX>
        );
    };
    const rtaaeligDataGet = (colData, rowData, index) => {
        return (
            <UX
                id={`rtaaeligData_${rowData.lineNumber}`}
                type="checkbox"
                model={`petitionPotentialClmtViewModels[${rowData.lineNumber - 1}].rtaaEligIn`}
                disabled={AppContext.model.getValue(
                    `petitionPotentialClmtViewModels[${rowData.lineNumber - 1}].unCheck`,
                )}
                trueValue={'Y'}
                falseValue={'N'}></UX>
        );
    };
    const deleteData = (index, rowData, rowindex) => {
        return (
            <UX
                id={`deleteData_${rowData.$id}`}
```
AFTER (ADA compliant):
```jsx
        return (
            <UX
                id={`rtaaeligData_${rowIndex}`}
                type="checkbox"
                model={`selectedPetitionPotentialClmtViewModels[${rowIndex}].rtaaEligIn`}
                trueValue={'Y'}
                falseValue={'N'}
                ariaLabelText={Util.getLabelValue('rtaaeligheader')}
                labelKey="rtaaeligheader"
                className="checkboxtable"></UX>
        );
    };
    const rtaaeligDataGet = (colData, rowData, index) => {
        return (
            <UX
                id={`rtaaeligData_${rowData.lineNumber}`}
                type="checkbox"
                model={`petitionPotentialClmtViewModels[${rowData.lineNumber - 1}].rtaaEligIn`}
                disabled={AppContext.model.getValue(
                    `petitionPotentialClmtViewModels[${rowData.lineNumber - 1}].unCheck`,
                )}
                trueValue={'Y'}
                falseValue={'N'}
                ariaLabelText={Util.getLabelValue('rtaaeligheader')}
                labelKey="rtaaeligheader"
                className="checkboxtable"></UX>
        );
    };
    const deleteData = (index, rowData, rowindex) => {
        return (
            <UX
                id={`deleteData_${rowData.$id}`}
```

---

## ADA FIX (checkbox) from app/src/Pages/Revenue/Workflow/WorkflowSearch/#Index.root.jsx
BEFORE:
```jsx
                return (
                    <UX
                        type="checkbox"
                        model={`workflowSearchResults[${index}][${column.dataKey}]`}
                        labelKey={Util.getLabelValue('workflowsearchlbl')}
                        className='hideCustomLabel'
                    />
                );
            case 'reftable':
                return stringIsNullOrEmpty(rowData[column.dataKey]) ? Util.getRefTableDescriptionByCode(
                    column.reftablename,
                    rowData[column.dataKey]
```
AFTER (ADA compliant):
```jsx
                return (
                    <UX
                        type="checkbox"
                        model={`workflowSearchResults[${index}][${column.dataKey}]`}
                        labelKey={Util.getLabelValue('workflowsearchlbl')}
                        className='hideCustomLabel'
                        ariaLabelText={`select row ${index + 2}`}
                    />
                );
            case 'reftable':
                return stringIsNullOrEmpty(rowData[column.dataKey]) ? Util.getRefTableDescriptionByCode(
                    column.reftablename,
                    rowData[column.dataKey]
```

---

## ADA FIX (checkbox) from app/src/Pages/CrossMatches/NewHireCrossMatch/#Index.root.jsx
BEFORE:
```jsx
                .findIndex((x) => x.obj.ndnhSeqNu === row.obj.ndnhSeqNu);
            return (
                <UX
                    id={`check_${indexVal}`}
                    type="checkbox"
                    text=""
                    checked={`newHireCrossMatch[${indexVal}].isSelected`}
                    model={`newHireCrossMatch[${indexVal}].isSelected`}
                />
            );
        }
    };
```
AFTER (ADA compliant):
```jsx
                .findIndex((x) => x.obj.ndnhSeqNu === row.obj.ndnhSeqNu);
            return (
                <UX
                    id={`check_${indexVal}`}
                    type="checkbox"
                    text=""
                    ariaLabelText={Util.getLabelValue('claimantID') + ' ' + AppContext.model.getValue('newHireCrossMatch')[indexVal]?.obj?.claimantId}
                    checked={`newHireCrossMatch[${indexVal}].isSelected`}
                    model={`newHireCrossMatch[${indexVal}].isSelected`}
                />
            );
        }
    };
```

---

## ADA FIX (checkbox) from app/src/Pages/EmployerCertification/WorkshareClaim/#Index.root.jsx
BEFORE:
```jsx
            AppContext.model.setValue(
                `getAllEmpDetails[${findIndexWithId(rowData.$id)}].hrsWrkdNU`,
                AppContext.model.getValue(
                    `getAllEmpDetails[${findIndexWithId(rowData.$id)}].hrsWrkdNU`,
                ),
            );
            setEnableSave(true);
        };
        return (
            <UX
                id={`isExcluded_${rowData.$id}`}
                ariaLabelText={Util.getLabelValue('excldclaimantcolkey')}
                type="checkbox"
                trueValue={'Y'}
                falseValue={'N'}
                change={onCheckboxChange}
                labelKey={Util.getLabelValue('excldclaimantcolkey')}
                className='hideCustomLabel'
```
AFTER (ADA compliant):
```jsx
            AppContext.model.setValue(
                `getAllEmpDetails[${findIndexWithId(rowData.$id)}].hrsWrkdNU`,
                AppContext.model.getValue(
                    `getAllEmpDetails[${findIndexWithId(rowData.$id)}].hrsWrkdNU`,
                ),
            );
            setChangesMade(true);
            setEnableSave(true);
        };
        const rowSsn = rowData.ssn.length === appConstants.ssnLength ? maskSsn(rowData.ssn) : rowData.ssn;
        return (
            <UX
                id={`isExcluded_${rowData.$id}`}
                ariaLabelText={Util.getLabelValue('ExcludeSSNaria') + ' ' + rowSsn}
                type="checkbox"
                trueValue={'Y'}
                falseValue={'N'}
                change={onCheckboxChange}
                labelKey={Util.getLabelValue('excldclaimantcolkey')}
                className='hideCustomLabel'
```

---

## ADA FIX (checkbox) from app/src/Pages/IB6PaperBillDataEntry/#index.root.jsx
BEFORE:
```jsx
        return (
            <UX
                id={`update-${rowData.$id}`}
                type="checkbox"
                trueValue="Y"
                falseValue="N"
                className="legendRemove"
                model={`ib6PaperBillModel[${index}].isChecked`}
            />
        );
    };

```
AFTER (ADA compliant):
```jsx
        return (
            <UX
                id={`update-${rowData.$id}`}
                type="checkbox"
                trueValue="Y"
                falseValue="N"
                ariaLabelText={Util.getLabelValue("selectlbl") + " " + Util.getLabelValue("ssnlbl") + " " + rowData.ssn}
                className="legendRemove"
                model={`ib6PaperBillModel[${index}].isChecked`}
            />
        );
    };

```

---

## ADA FIX (checkbox) from app/src/Pages/Benefits/Workshare/EmployerCertification/WorkshareMissedWeekCertification/#Index.root.jsx
BEFORE:
```jsx
                }
            }, 100);
            AppContext.model.setValue('showSpinner', false);
        }
    };

    const isSelectedGroup = (colData, row, index) => {
        return (
            <UX
                id={`isSelectedGroup_${row.$id}`}
                className="mt-0"
                type="checkbox"
                trueValue={true}
                ariaLabelText={Util.getLabelValue('selectcolkey') + ' ' + Util.getLabelValue('BenefitWeek') + ' ' + getDate(row.missedWKStartDT, 'MM-DD-yyyy') + ' ' + Util.getLabelValue('ForSSN') + ' ' + row.ssn}
                falseValue={false}
                arialabel={Util.getLabelValue('SlctClmnt')}
                model={`getAllWSDetails[${findIndexWithId(row.rowId, "getAllWSDetails")}].isChecked`}></UX>
        );
    };

    const isSelected = (colData, row, index) => {
        return (
            <UX
                id={`isSelected${row.$id}`}
                className="mt-0"
                type="checkbox"
                trueValue={true}
                falseValue={false}
                ariaLabelText={Util.getLabelValue('selectcolkey') + ' ' + Util.getLabelValue('BenefitWeek') + ' ' + getDate(row.missedWKStartDT, 'MM-DD-yyyy') + ' ' + Util.getLabelValue('ForSSN') + ' ' + row.ssn}
                model={`selectedMissWS[${findIndexWithId(row.rowId, "selectedMissWS")}].isChecked`}></UX>
        );
    };

    const formatDate = (_colData, rowData, index) => {
        return (
            <UX type="section" sectionType="span">
                {getDate(_colData, 'MM-DD-yyyy')}
            </UX>
        );
```
AFTER (ADA compliant):
```jsx
                }
            }, 100);
            AppContext.model.setValue('showSpinner', false);
        }
    };

    const formatDate = (_colData, rowData, index) => {
        return (
            <UX type="section" sectionType="span">
                {getDate(_colData, 'MM-DD-yyyy')}
            </UX>
        );
```

---

## ADA FIX (checkbox) from app/src/Pages/Benefits/NonMonetary/Advocacy/AdvocateAppealSearch/Index.jsx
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

## ADA FIX (checkbox) from app/src/Pages/Benefits/Monetary/InsideClaimInquiry/#index.root.jsx
BEFORE:
```jsx
                {formatAmount(total)}
            </UX>
        );
    };

    const exclude = (colData, rowData, index) => {
        const claimantNameText = rowData?.claimantName?.toString?.().trim?.();
        const ariaLabelText = claimantNameText
            ? `${Util.getLabelValue('excludecalculation')} ${claimantNameText}`
            : Util.getLabelValue('excludecalculation');
        return (
            <UX
                id={`exld_${rowData.$id}`}
                type="checkbox"
                labelKey={ariaLabelText}
                model={`monetarydata[${index}].excludeFromCalculation`}
                ariaLabelText={Util.getLabelValue("excludecalculation")}
                className="checkBoxTextNone"
            />
        );
    };

    const addEmployer = async () => {
```
AFTER (ADA compliant):
```jsx
                {formatAmount(total)}
            </UX>
        );
    };

    const exclude = (colData, rowData, index) => {
        const claimantNameText = rowData?.claimantName?.toString?.();
        const ariaLabelText = claimantNameText
            ? `${claimantNameText}`
            : '';
        return (
            <UX
                id={`exld_${rowData.$id}`}
                type="checkbox"
                labelKey="excludecalculation"
                model={`monetarydata[${index}].excludeFromCalculation`}
                ariaLabelText={ariaLabelText}
                className="checkBoxTextNone"
            />
        );
    };

    const addEmployer = async () => {
```

---

## ADA FIX (checkbox) from app/src/Pages/Benefits/Monetary/InsideClaimInquiry/#index.root.jsx
BEFORE:
```jsx
                {formatAmount(total)}
            </UX>
        );
    };

    const exclude = (colData, rowData, index) => {
        return (
            <UX
                id={`exld_${rowData.$id}`}
                type="checkbox"
                labelKey="excludecalculation"
                model={`monetarydata[${index}].excludeFromCalculation`}
                text=""
                ariaLabelText={Util.getLabelValue("excludecalculation")}
                className="checkBoxTextNone"
            />
        );
    };

```
AFTER (ADA compliant):
```jsx
                {formatAmount(total)}
            </UX>
        );
    };

    const exclude = (colData, rowData, index) => {
        const claimantNameText = rowData?.claimantName?.toString?.().trim?.();
        const ariaLabelText = claimantNameText
            ? `${Util.getLabelValue('excludecalculation')} ${claimantNameText}`
            : Util.getLabelValue('excludecalculation');
        return (
            <UX
                id={`exld_${rowData.$id}`}
                type="checkbox"
                labelKey={ariaLabelText}
                model={`monetarydata[${index}].excludeFromCalculation`}
                ariaLabelText={Util.getLabelValue("excludecalculation")}
                className="checkBoxTextNone"
            />
        );
    };

```

---

## ADA FIX (checkbox) from app/src/Pages/Benefits/Monetary/OutsideClaimInquiry/#index.root.jsx
BEFORE:
```jsx
                wrapperClass="hideCustomLabel"
            />
        );
    };

    const excludeCol = (colData, rowData, index) => {
        return (
            <UX
                id={`exld_${rowData.$id}`}
                type="checkbox"
                model={`wageInformation[${rowData.$id - 1}].excludeFromCalculation`}
                ariaLabelText={Util.getLabelValue("excludecalculation")}
                className="checkBoxTextNone"
            />
        );
    };

    const usedIn1 = (colData, rowData, index) => {
```
AFTER (ADA compliant):
```jsx
                wrapperClass="hideCustomLabel"
            />
        );
    };

    const excludeCol = (colData, rowData, index) => {
        const claimantNameText = rowData?.claimantName?.toString?.().trim?.();
        const ariaLabelText = claimantNameText
            ? `${Util.getLabelValue('excludecalculation')} ${claimantNameText}`
            : Util.getLabelValue('excludecalculation');
        return (
            <UX
                id={`exld_${rowData.$id}`}
                type="checkbox"
                model={`wageInformation[${rowData.$id - 1}].excludeFromCalculation`}
                ariaLabelText={ariaLabelText}
                className="checkBoxTextNone"
            />
        );
    };

    const usedIn1 = (colData, rowData, index) => {
```

---

## ADA COMPLIANT PATTERN (checkbox) from app\src\Pages\EBStates\#index.root.jsx
```jsx
<UX
                type="checkbox"
                // eslint-disable-next-line no-useless-concat
                ariaLabelText={`${rowData.display || rowData.name || rowData.code}` + ' ' + Util.getLabelValue('statehr')}
                id={`checkUncheckEbStateInEffect${rowData.$id}`}
                model={`selectedEBInStates[${rowData.$id}]`}
                trueValue={rowData}
                falseValue={null}
                className="mb-0">
```

---

## ADA COMPLIANT PATTERN (checkbox) from app\src\Pages\EBStates\#index.root.jsx
```jsx
<UX
                type="checkbox"
                // eslint-disable-next-line no-useless-concat
                ariaLabelText={`${rowData.display || rowData.name || rowData.code}` + ' ' + Util.getLabelValue('statehr')}
                id={`checkUncheckEbStateNotInEffect${rowData.$id}`}
                model={`selectedEBNotInStates[${rowData.$id}]`}
                trueValue={rowData}
                falseValue={null}
                className="mb-0">
```

---

## ADA COMPLIANT PATTERN (checkbox) from app\src\Pages\ExtensionProgram\ExtensionProgram.jsx
```jsx
<UX
                                            disabled={AppContext.model.getValue('programExt.updateOprtn')}
                                            type="checkbox"
                                            id="wbaCheckboxid"
                                            ariaLabelText={Util.getLabelValue('wbaCheckbox')}
                                            model="programExt.bpWbaIn"
                                            trueValue="Y"
                                            falseValue="N"
                                        />
```

---

## ADA COMPLIANT PATTERN (checkbox) from app\src\Pages\ExtensionProgram\ExtensionProgram.jsx
```jsx
<UX
                                            disabled={AppContext.model.getValue('programExt.updateOprtn')}
                                            type="checkbox"
                                            id="highQtrCheckboxid"
                                            ariaLabelText={Util.getLabelValue('highQtrCheckbox')}
                                            model="programExt.bpHqwIn"
                                            trueValue="Y"
                                            falseValue="N"
                                        />
```

---

## ADA COMPLIANT PATTERN (checkbox) from app\src\Pages\ExtensionProgram\ExtensionProgram.jsx
```jsx
<UX
                                            disabled={AppContext.model.getValue('programExt.updateOprtn')}
                                            type="checkbox"
                                            id="fullTimeWkCheckboxid"
                                            ariaLabelText={Util.getLabelValue('fullTimeWkCheckbox')}
                                            model="programExt.bpFulltimeWorkIn"
                                            trueValue="Y"
                                            falseValue="N"
                                        />
```

---

## ADA COMPLIANT PATTERN (checkbox) from app\src\Pages\IB13SearchMessage\#index.root.jsx
```jsx
<UX
                key={index}
                name={`rowClick-${index}`}
                type="checkbox"
                ariaLabelText={Util.getLabelValue('selectlabel') + ' ' + Util.getLabelValue('messageidlbl') + ' ' + _rowData.msgId}
                model={`ib13SearchResult[${index}].selected`}
                labelKey="selectlabel"
                className="checkboxtable"
            />
```

---

## ADA COMPLIANT PATTERN (checkbox) from app\src\Pages\IB6PaperBillDataEntry\#index.root.jsx
```jsx
<UX
                id={`update-${rowData.$id}`}
                type="checkbox"
                trueValue="Y"
                falseValue="N"
                ariaLabelText={Util.getLabelValue("selectlbl") + " " + Util.getLabelValue("ssnlbl") + " " + rowData.ssn}
                className="checkboxtable"
                model={`ib6PaperBillModel[${index}].isChecked`}
            />
```

---

## ADA COMPLIANT PATTERN (checkbox) from app\src\Pages\InsideClaimInquiry\#index.root.jsx
```jsx
<UX
                id={`exld_${rowData?.$id}`}
                labelKey="excludecheckbox"
                type="checkbox"
                model={`monetarydata[${index}].excludeFromCalculation`}
                ariaLabelText={appConstants.exclude + " " + ariaLabelText}
                className="checkBoxTableTextNone"
            />
```

---

## ADA COMPLIANT PATTERN (checkbox) from app\src\Pages\MultiClaimantFactFindingSummary\MultiClaimantFactFindingSummary.jsx
```jsx
<UX
                id={`selectNoteInput_${row.$id}`}
                ariaLabelText={`${Util.getLabelValue('defaultselect')} ${Util.getLabelValue('from')} ${row.userName}`}
                type="checkbox"
                value={row} />
```

---

## ADA COMPLIANT PATTERN (checkbox) from app\src\Pages\OutsideClaimInquiry\#index.root.jsx
```jsx
<UX
                id={`usedld_${rowData.$id}`}
                type="checkbox"
                labelKey="usedwages"
                model={`wageInformation[${rowData.$id - 1}].qtr1Used`}
                ariaLabelText={
                    (AppContext.model.getValue('qtrheadercolname3') || '') +
                    ' ' +
                    Util.getLabelValue('usedwages')
                }
                className="checkBoxTextNone"
                wrapperClass="hideCustomLabel"
            />
```

---

## ADA COMPLIANT PATTERN (checkbox) from app\src\Pages\OutsideClaimInquiry\#index.root.jsx
```jsx
<UX
                id={`usedld1_${rowData.$id}`}
                type="checkbox"
                labelKey="usedwages"
                model={`wageInformation[${rowData.$id - 1}].qtr2Used`}
                ariaLabelText={
                    "2nd Qtr 2025  " +
                    ' ' +
                    Util.getLabelValue('usedwages')
                }
                className="checkBoxTextNone"
                wrapperClass="hideCustomLabel"
            />
```

---

## ADA COMPLIANT PATTERN (checkbox) from app\src\Pages\OutsideClaimInquiry\#index.root.jsx
```jsx
<UX
                id={`usedld2_${rowData.$id}`}
                type="checkbox"
                labelKey="usedwages"
                ariaLabelText={
                    "1st Qtr 2025  " +
                    ' ' +
                    Util.getLabelValue('usedwages')
                }
                model={`wageInformation[${rowData.$id - 1}].qtr3Used`}
                className="checkBoxTextNone"
                wrapperClass="hideCustomLabel"
            />
```

---

## ADA COMPLIANT PATTERN (checkbox) from app\src\Pages\OutsideClaimInquiry\#index.root.jsx
```jsx
<UX
                id={`usedld3_${rowData.$id}`}
                type="checkbox"
                labelKey="usedwages"
                model={`wageInformation[${rowData.$id - 1}].qtr4Used`}
                className="checkBoxTextNone"
                ariaLabelText={
                    "4th Qtr 2025  " +
                    ' ' +
                    Util.getLabelValue('usedwages')
                }
                wrapperClass="hideCustomLabel"
            />
```

---

## ADA COMPLIANT PATTERN (checkbox) from app\src\Pages\TransactionSearch\#index.root.jsx
```jsx
<UX
                                                                        text={`${keys.key} (${keys.doc_count})`}
                                                                        ariaLabelText={`${keys.key} (${keys.doc_count})`}
                                                                        type="checkbox"
                                                                        change={() => {
                                                                            toggleSearchResults();
                                                                        }}
                                                                        value={`${item.categoryName}:${keys.key}`}>
```

---

## ADA COMPLIANT PATTERN (checkbox) from app\src\Pages\UCXandUCFETransactionSearch\#index.root.jsx
```jsx
<UX
                                                                id={checkboxId}
                                                                type="checkbox"
                                                                text={`${keys.key} (${keys.doc_count})`}
                                                                ariaLabelText={`${keys.key} (${keys.doc_count})`}
                                                                value={`${item.categoryName}:${keys.key}`}
                                                                change={() => toggleSearchResults()}
                                                            />
```

---

## ADA COMPLIANT PATTERN (checkbox) from app\src\Pages\ViewAndMaintain\WithdrawClaimRequest\#index.root.jsx
```jsx
<UX
                                    id="claimalreadypaidid"
                                    model="withdrawClaimRequest.claimAlreadyPaid"
                                    type="checkbox"
                                    wrapperClass="hideCustomLabel"
                                    text=""
                                    ariaLabelText={Util.getLabelValue('confirmCertified')}
                                    trueValue={true}
                                    falseValue=""
                                    change={(e) => {
                                        AppContext.model.setValue('showClaimAlreadyPaidError', !e.target.checked);
                                    }}>
```

---

## ADA COMPLIANT PATTERN (checkbox) from app\src\Pages\ViewAndMaintain\TRA\AddTAAPetition-Non-ColoradoEmployerInformation\#index.root.jsx
```jsx
<UX
                id={`rtaaeligData_${rowIndex}`}
                type="checkbox"
                model={`selectedPetitionPotentialClmtViewModels[${rowIndex}].rtaaEligIn`}
                trueValue={'Y'}
                falseValue={'N'}
                ariaLabelText={Util.getLabelValue('rtaaeligheader')}
                labelKey="rtaaeligheader"
                className="checkboxtable">
```

---

## ADA COMPLIANT PATTERN (checkbox) from app\src\Pages\ViewAndMaintain\TRA\AddTAAPetition-Non-ColoradoEmployerInformation\#index.root.jsx
```jsx
<UX
                id={`rtaaeligData_${rowData.lineNumber}`}
                type="checkbox"
                model={`petitionPotentialClmtViewModels[${rowData.lineNumber - 1}].rtaaEligIn`}
                disabled={AppContext.model.getValue(
                    `petitionPotentialClmtViewModels[${rowData.lineNumber - 1}].unCheck`,
                )}
                trueValue={'Y'}
                falseValue={'N'}
                ariaLabelText={Util.getLabelValue('rtaaeligheader')}
                labelKey="rtaaeligheader"
                className="checkboxtable">
```

---

## ADA COMPLIANT PATTERN (checkbox) from app\src\Pages\ViewAndMaintain\TRA\GeneralInformationScreen\#index.root.jsx
```jsx
<UX
                id={`certifiedEmpViewModels_${rowData.$id}`}
                type="checkbox"
                ariaLabelText={Util.getLabelValue("deleteheader") + ' ' + empname}
                model={`certifiedEmpViewModels[${correctIndex}].checkedIn`}
                trueValue={true}
                falseValue={false}>
```

---

## ADA COMPLIANT PATTERN (checkbox) from app\src\Pages\ViewAndMaintain\PersonalInformation\RequestForUpdateChange\#index.root.jsx
```jsx
<UX
                                                    id={rqstUpdateChangeRsn.code}
                                                    model={`rqstUpdateChangeRsn.[${rqstUpdateChangeRsn.code}]`}
                                                    text={rqstUpdateChangeRsn.description}
                                                    ariaLabelText={rqstUpdateChangeRsn.description}
                                                    type="checkbox"
                                                    arialabelledby={rqstUpdateChangeRsn.code}
                                                    trueValue={appConstants.yes}
                                                    falseValue={appConstants.no}
                                                />
```