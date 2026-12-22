# ADA examples for Lift <UX type="hyperLink">

---

## ADA FIX (hyperLink) from app/src/Pages/Advocacy/AdvocacyInvoice/Index.jsx
BEFORE:
```jsx
                                <UX
                                    type="hyperLink"
                                    postIconClass="fas fa-plus"
                                    mode="secondary"
                                    labelKey="add"
                                    role="button"
                                    ariaLabel={Util.getLabelValue('add') + ' ' + Util.getLabelValue('serviceDetails') + ' ' + appConstant.opensamodal}
                                    click={() => {
                                        Navigate.to(
                                            '/Advocacy/AdvocateAppealSearch',
                                            {
                                                model: {
                                                    InvoiceNu:
```
AFTER (ADA compliant):
```jsx
                                <UX
                                    type="hyperLink"
                                    postIconClass="fas fa-plus"
                                    mode="secondary"
                                    labelKey="add"
                                    role="button"
                                    ariaLabel={Util.getLabelValue('add') + ' ' + Util.getLabelValue('serviceDetails')}
                                    click={() => {
                                        Navigate.to(
                                            '/Advocacy/AdvocateAppealSearch',
                                            {
                                                model: {
                                                    InvoiceNu:
```

---

## ADA FIX (hyperLink) from app/src/Pages/Advocacy/AdvocacyInvoice/Index.jsx
BEFORE:
```jsx
                                <UX
                                    type="hyperLink"
                                    postIconClass="fas fa-plus"
                                    mode="secondary"
                                    labelKey="add"
                                    role="button"
                                    ariaLabel={Util.getLabelValue('add') + ' ' + Util.getLabelValue('serviceDetails')+ ' ' + appConstant.opensamodal}
                                    click={() => {
                                        Navigate.to(
                                            '/Advocacy/AdvocateAppealSearch',
                                            {
                                                model: {
                                                    InvoiceNu:
```
AFTER (ADA compliant):
```jsx
                                <UX
                                    type="hyperLink"
                                    postIconClass="fas fa-plus"
                                    mode="secondary"
                                    labelKey="add"
                                    role="button"
                                    ariaLabel={Util.getLabelValue('add') + ' ' + Util.getLabelValue('serviceDetails') + ' ' + appConstant.opensamodal}
                                    click={() => {
                                        Navigate.to(
                                            '/Advocacy/AdvocateAppealSearch',
                                            {
                                                model: {
                                                    InvoiceNu:
```

---

## ADA FIX (hyperLink) from app/src/Pages/MultiClaimantFactFindingSummary/MultiClaimantFactFindingSummary.jsx
BEFORE:
```jsx
        return (
            row.enableCancel ?
                <UX
                    id={`actionoutstanding${row.$id}`}
                    type="hyperLink"
                    showIf={row.enableCancel}
                    click={() => {
                        this.actionCancelClick(row);
                    }}>{Util.getLabelValue('cancel')}
                </UX> : 'N/A'
        )
    };

    brieffactOutstandingClick = (row) => {
        Navigate.to('/GatherFactFinding', {
            model: {
```
AFTER (ADA compliant):
```jsx
        return (
            row.enableCancel ?
                <UX
                    id={`actionoutstanding${row.$id}`}
                    type="hyperLink"
                    showIf={row.enableCancel}
                    ariaLabel="cancel open a dialog"
                    role="button"
                    click={() => {
                        this.actionCancelClick(row);
                    }}>{Util.getLabelValue('cancel')}
                </UX>
                : 'N/A'
        )
    };

    brieffactOutstandingClick = (row) => {
        Navigate.to('/GatherFactFinding', {
            model: {
```

---

## ADA FIX (hyperLink) from app/src/Pages/MultiClaimantFactFindingSummary/MultiClaimantFactFindingSummary.jsx
BEFORE:
```jsx
            }
        } catch {
        } finally {
            AppContext.model.setValue('showSpinner', false);
        }
    };

    factfindingSummarySearch = async () => {
        if (
            AppContext.model.getValue('factFindingSearchRequest.summaryFilter') !==
            appConstant.notes
        ) {
            this.factFindingSearchSummaryData();
```
AFTER (ADA compliant):
```jsx
            }
        } catch {
        } finally {
            AppContext.model.setValue('showSpinner', false);
        }
    };
    headerFormatter() {
        return (
            <UX type="hyperLink" id="selectall" role="button" labelKey="selectAll" ></UX>
        )
    }
    factfindingSummarySearch = async () => {
        if (
            AppContext.model.getValue('factFindingSearchRequest.summaryFilter') !==
            appConstant.notes
        ) {
            this.factFindingSearchSummaryData();
```

---

## ADA FIX (hyperLink) from app/src/Pages/Advocacy/AdvocacyInvoice/Index.jsx
BEFORE:
```jsx
                                <UX
                                    type="hyperLink"
                                    postIconClass="fas fa-plus"
                                    mode="secondary"
                                    labelKey="add"
                                    role="button"
                                    ariaLabel={Util.getLabelValue('add') + ' ' + Util.getLabelValue('appealId')}
                                    click={() => {
                                        Navigate.to(
                                            '/Advocacy/AdvocateAppealSearch',
                                            {
                                                model: {
                                                    InvoiceNu:
```
AFTER (ADA compliant):
```jsx
                                <UX
                                    type="hyperLink"
                                    postIconClass="fas fa-plus"
                                    mode="secondary"
                                    labelKey="add"
                                    role="button"
                                    ariaLabel={Util.getLabelValue('add') + ' ' + Util.getLabelValue('serviceDetails')+ ' ' + appConstant.opensamodal}
                                    click={() => {
                                        Navigate.to(
                                            '/Advocacy/AdvocateAppealSearch',
                                            {
                                                model: {
                                                    InvoiceNu:
```

---

## ADA FIX (hyperLink) from app/src/Pages/Advocacy/AdvocacyInvoice/Index.jsx
BEFORE:
```jsx

                            <UX type="column" className="pl-2 ml-2 mt-3">
                                <UX
                                    type="hyperLink"
                                    postIconClass="fas fa-plus"
                                    mode="secondary"
                                    labelKey="add"
                                    ariaLabel={Util.getLabelValue('add') + ' ' + Util.getLabelValue('notes') + ' ' + appConstant.opensamodal}
                                    click={showAddNotes}></UX>
                            </UX>
                        </UX>
                        <UX
```
AFTER (ADA compliant):
```jsx

                            <UX type="column" className="pl-2 ml-2 mt-3">
                                <UX
                                    type="hyperLink"
                                    postIconClass="fas fa-plus"
                                    mode="secondary"
                                    role="button"
                                    labelKey="add"
                                    ariaLabel={Util.getLabelValue('add') + ' ' + Util.getLabelValue('notes') + ' ' + appConstant.opensamodal}
                                    click={showAddNotes}></UX>
                            </UX>
                        </UX>
                        <UX
```

---

## ADA FIX (hyperLink) from app/src/Pages/Appeal/ScheduleStaffCalender/#index.root.jsx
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

## ADA FIX (hyperLink) from app/src/Pages/Appeal/ScheduleStaffCalender/#index.root.jsx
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

## ADA FIX (hyperLink) from app/src/Pages/Appeal/ScheduleStaffCalender/#index.root.jsx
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

## ADA FIX (hyperLink) from app/src/Pages/PUA/PUAWageInformation/#Index.root.jsx
BEFORE:
```jsx

    const View = (column, row, index) => {
        return (
            <UX
                id={`viewReporting_${row.$id}`}
                type="hyperLink"
                click={() => {
                    ViewDocument(row);
                }}>
                {'View'}
            </UX>
        );
```
AFTER (ADA compliant):
```jsx

    const View = (column, row, index) => {
        return (
            <UX
                id={`viewReporting_${row.$id}`}
                type="hyperLink"
                role="button"
                ariaLabel={Util.getLabelValue('view') + ' ' + appConstants.opensamodal}
                click={() => {
                    ViewDocument(row);
                }}>
                {'View'}
            </UX>
        );
```

---

## ADA FIX (hyperLink) from app/src/Pages/Revenue/EmployerHome/#Index.root.jsx
BEFORE:
```jsx
            <UX type="column" className="text-right expandclass d-flex justify-content-end">
                <UX
                    selector="#tpaTooltip"
                    position="top"
                    type="tooltip"
                    tooltipIcon="fa fa-info-circle"
                    ariaLabel={ Util.getLabelValue('tooltiplabel')}
                    >
                    <UX type="section" labelKey="tpaTooltip"></UX>
                </UX>
                <UX type="section" id={`TPA - ${stateId}`} sectionType="span" className="align-self-center tooltipmanipulation">
                    <UX
                        type="hyperLink"
                        id="TPAtooltip"
```
AFTER (ADA compliant):
```jsx
            <UX type="column" className="text-right expandclass d-flex justify-content-end">
                <UX
                    selector="#tpaTooltip"
                    position="top"
                    type="tooltip"
                    tooltipIcon="fa fa-info-circle"
                    ariaLabel={Util.getLabelValue('tooltiplabel')}
                >
                    <UX type="section" labelKey="tpaTooltip"></UX>
                </UX>
                <UX type="section" id={`TPA - ${stateId}`} sectionType="span" className="align-self-center tooltipmanipulation">
                    <UX
                        type="hyperLink"
                        id="TPAtooltip"
```

---

## ADA FIX (hyperLink) from app/src/Pages/Appeal/ScheduleStaffCalender/#index.root.jsx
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

## ADA FIX (hyperLink) from app/src/Pages/Appeal/ScheduleStaffCalender/#index.root.jsx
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

## ADA FIX (hyperLink) from app/src/Pages/Appeal/ScheduleStaffCalender/#index.root.jsx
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

## ADA FIX (hyperLink) from app/src/Pages/ViewAndMaintain/PaymentSummary/PaymentSummary.jsx
BEFORE:
```jsx
            return (row.hasOP ?
                <UX
                    type="hyperLink"
                    className="editduapgm-link-color"
                    click={() => {
                        this.navigateToOverPayment(row);
                    }}
                    ariaLabel={Util.getLabelValue('overPaymentDtlsAriaLbl')}
                >
                    {' '}
                    {row.hasOP}
                </UX>
                : Util.getLabelValue('NotApplicable')
            );
        } else {
            return (
                <UX type="section" sectionType="span" ariaLabel={appConstants.nodesc}>
                    {' '}
                    {row.hasOP}
                </UX>
            );
        }
    };
```
AFTER (ADA compliant):
```jsx
            return (row.hasOP ?
                <UX
                    type="hyperLink"
                    className="editduapgm-link-color"
                    click={() => {
                        this.navigateToOverPayment(row);
                    }}>
                    {' '}
                    {row.hasOP}
                </UX>
                : Util.getLabelValue('NotApplicable')
            );
        } else {
            return (
                <UX type="section" sectionType="span">
                    {' '}
                    {row.hasOP}
                </UX>
            );
        }
    };
```

---

## ADA FIX (hyperLink) from app/src/Pages/ViewAndMaintain/WithdrawClaimRequest/#index.root.jsx
BEFORE:
```jsx
            <UX type="section">
                <UX type="section" sectionType="span" labelKey="claimalreadypaid"></UX>
                <UX
                    type="hyperLink"
                    labelKey="certifiedlbl"
                    role="button"
                    ariaLabel={Util.getLabelValue('openDialog')}
                    className="checkBoxTextAlign justify-content-center prelimCheckBox text-decoration-none space-right"
                    click={() => {
                        showDataPrivacyModal();
                    }}></UX>
                <UX type="section" sectionType="span" labelKey="claimalreadypaid2"></UX>
            </UX>
```
AFTER (ADA compliant):
```jsx
            <UX type="section">
                <UX type="section" sectionType="span" labelKey="claimalreadypaid"></UX>
                <UX
                    type="hyperLink"
                    labelKey="certifiedlbl"
                    role="button"
                    ariaLabel={Util.getLabelValue('certifiedlbl') + ' ' + Util.getLabelValue('openDialog')}
                    className="checkBoxTextAlign justify-content-center prelimCheckBox text-decoration-none space-right"
                    click={() => {
                        showDataPrivacyModal();
                    }}></UX>
                <UX type="section" sectionType="span" labelKey="claimalreadypaid2"></UX>
            </UX>
```

---

## ADA FIX (hyperLink) from app/src/Pages/Revenue/WageDetail/AdjustWages/AdjustWages.jsx
BEFORE:
```jsx
        }
    }
    headerFormatter() {
        return (
            <UX type="section" sectionType="span">
                <UX type="hyperLink" id="selectall" role="button" className="selectallbutton" labelKey="selectall"></UX>
                <UX linkWith="selectall" position="bottom" type="tooltip" 
                 ariaLabel={ Util.getLabelValue('tooltiplabel')}
                labelKey="adjustrecordsmorethan100" wraperclassName="pl-2"></UX>
            </UX>

        )
    }

    formatunit = (colData, rowData, index) => {
```
AFTER (ADA compliant):
```jsx
        }
    }
    headerFormatter() {
        return (
            <UX type="section" sectionType="span">
                <UX type="hyperLink" id="selectall" role="button" className="selectallbutton" labelKey="selectall"></UX>
                <UX linkWith="selectall" position="bottom" type="tooltip"
                    ariaLabel={Util.getLabelValue('tooltiplabel')}
                    labelKey="adjustrecordsmorethan100" wraperclassName="pl-2"></UX>
            </UX>

        )
    }

    formatunit = (colData, rowData, index) => {
```

---

## ADA FIX (hyperLink) from app/src/Pages/ViewAndMaintain/TRA/GeneralInformationScreen/#index.root.jsx
BEFORE:
```jsx
                taaEmprId: rowData.taaEmployerID,
            },
        });
    };

    const viewData = (type, rowData) => {
        return (
            <UX
                type="hyperLink"
                labelKey="view"
                id={`type${rowData.$id}`}
                click={() => handleNavigateClicked(type, rowData)}></UX>
        );
    };

    const emplegalna = (type, rowData) => {
        return isEmptyOrUndefined(rowData.emprNA) ? rowData.emprNA : Util.getLabelValue('notavailble');
```
AFTER (ADA compliant):
```jsx
                taaEmprId: rowData.taaEmployerID,
            },
        });
    };

    const viewData = (type, rowData) => {
        const empname = isEmptyOrUndefined(rowData.emprNA) ? rowData.emprNA : '';
        return (
            <UX
                type="hyperLink"
                labelKey="view"
                id={`type${rowData.$id}`}
                ariaLabel={Util.getLabelValue("view") + ' ' + empname}
                click={() => handleNavigateClicked(type, rowData)}></UX>
        );
    };

    const emplegalna = (type, rowData) => {
        return isEmptyOrUndefined(rowData.emprNA) ? rowData.emprNA : Util.getLabelValue('notavailble');
```

---

## ADA FIX (hyperLink) from app/src/Pages/RTAA/Certification/#index.root.jsx
BEFORE:
```jsx
                                type="hyperLink"
                                labelKey="dataprivacylbl"
                                className="checkBoxTextAlign justify-content-center prelimCheckBox text-decoration-none data-privacy-link-dtmb"
                                click={() => {
                                    showDataPrivacyModal();
                                }}
                                ariaDescribedby="dialogue1"></UX>
                        </UX>
                        <UX type="modal" className="ux-col-lg-5" isOpen={showDataPrivacyAuth}>
                            <UX type="section">
                                <UX type="row" className="border-bottom">
                                    <UX type="column">
                                        <UX
```
AFTER (ADA compliant):
```jsx
                                type="hyperLink"
                                labelKey="dataprivacylbl"
                                className="checkBoxTextAlign justify-content-center prelimCheckBox text-decoration-none data-privacy-link-dtmb"
                                click={() => {
                                    showDataPrivacyModal();
                                }}
                                ariaLabel={`${Util.getLabelValue('dataprivacylbl')} ${appConstants.opensamodal}`}></UX>
                        </UX>
                        <UX type="modal" className="ux-col-lg-5" isOpen={showDataPrivacyAuth}>
                            <UX type="section">
                                <UX type="row" className="border-bottom">
                                    <UX type="column">
                                        <UX
```

---

## ADA FIX (hyperLink) from app/src/Pages/ViewAndMaintain/PaymentSummary/PaymentSummary.jsx
BEFORE:
```jsx
        return (
            row.paymentID ?
                <UX
                    id={`viewReportingUnit_${row.$id}`}
                    type="hyperLink"
                    role="button"
                    ariaLabel={row.paymentID + ' ' + Util.getLabelValue('ViewPaymentsAriaLbl')}
                    className="editduapgm-link-color"
                    click={() => {
                        this.selectedRow(row);
                    }}
                > {row.paymentID}
                </UX> : Util.getLabelValue('NotApplicable')
```
AFTER (ADA compliant):
```jsx
        return (
            row.paymentID ?
                <UX
                    id={`viewReportingUnit_${row.$id}`}
                    type="hyperLink"
                    role="button"
                    ariaLabel={row.paymentID + ' ' + Util.getLabelValue('ViewPaymentsAriaLbl') + ' ' + Util.getLabelValue('opensadialog')}
                    className="editduapgm-link-color"
                    click={() => {
                        this.selectedRow(row);
                    }}
                > {row.paymentID}
                </UX> : Util.getLabelValue('NotApplicable')
```

---

## ADA FIX (hyperLink) from app/src/Pages/IB6StateSummaryAndDetails/#index.root.jsx
BEFORE:
```jsx
                        </UX>
                    </UX>
                </UX>
                <UX type="row" className="ux-col-xl-12 w-100">
                    <UX type="column" className="col-6 ux-col-lg-4 ux-col-md-4 pl-0">
                        <UX type="row">
                            <UX type="para" id="discrepanciesLbl" labelKey="discrepancies" className="kv-label mt-0 focus"></UX>
                            <UX
                                id="discrepanciesCount"
                                type="hyperLink"
                                aria-labelledby="discrepanciesLbl discrepanciesCount"
                                className="font-weight-bold ml-2 kv-value focus pl-2"
                                click={() => {
                                    handleDiscrepancyClick(
                                        AppContext.model.getValue('ib6Hdr.ib6HdrNU'),
                                    );
                                }}>
```
AFTER (ADA compliant):
```jsx
                        </UX>
                    </UX>
                </UX>
                <UX type="row" className="ux-col-xl-12 w-100">
                    <UX type="column" className="col-6 ux-col-lg-4 ux-col-md-4 pl-0">
                        <UX type="row">
                            <p className="sr-only">
                                {Util.getLabelValue('discrepancies') + ' ' + AppContext.model.getValue('ib6Hdr.discrepancyCount')}
                            </p>
                            <p id="discrepanciesLbl" className="kv-label mt-0 focus" aria-hidden="true">
                                {Util.getLabelValue('discrepancies')}
                            </p>
                            <UX
                                id="discrepanciesCount"
                                type="hyperLink"
                                ariaLabel={Util.getLabelValue('discrepancies') + ' ' + AppContext.model.getValue('ib6Hdr.discrepancyCount')}
                                className="font-weight-bold ml-2 kv-value focus pl-2"
                                click={() => {
                                    handleDiscrepancyClick(
                                        AppContext.model.getValue('ib6Hdr.ib6HdrNU'),
                                    );
                                }}>
```

---

## ADA FIX (hyperLink) from app/src/Pages/IB6StateSummaryAndDetails/#index.root.jsx
BEFORE:
```jsx

    const renderssn = (_colData, rowData) => {
        return (
            <UX
                id={`sumAmntCharged2-${rowData.id}`}
                type="hyperLink"
                click={() => {
                    navigateToIB6PaperBIll(rowData);
                }}>
                {AppContext.model.getValue('ib6SearchResult[0].iB6DtlViewModels.ssn')}
            </UX>
        );
```
AFTER (ADA compliant):
```jsx

    const renderssn = (_colData, rowData) => {
        return (
            <UX
                id={`sumAmntCharged2-${rowData.id}`}
                type="hyperLink"
                ariaLabel={Util.getLabelValue('ssnlbl') + " " + AppContext.model.getValue('ib6SearchResult[0].iB6DtlViewModels.ssn')}
                click={() => {
                    navigateToIB6PaperBIll(rowData);
                }}>
                {AppContext.model.getValue('ib6SearchResult[0].iB6DtlViewModels.ssn')}
            </UX>
        );
```

---

## ADA FIX (hyperLink) from app/src/Pages/IB6StateSummaryAndDetails/#index.root.jsx
BEFORE:
```jsx
                        </UX>
                    </UX>
                </UX>
                <UX type="row" className="ux-col-xl-12 w-100">
                    <UX type="column" className="col-6 ux-col-lg-4 ux-col-md-4 pl-0">
                        <UX type="row">
                            <UX type="para" labelKey="discrepancies" className="kv-label mt-0 focus" ></UX>
                            <UX
                                id="discrepanciesCount"
                                type="hyperLink"
                                className="font-weight-bold ml-2"
                                click={() => {
                                    handleDiscrepancyClick(
                                        AppContext.model.getValue('ib6Hdr.ib6HdrNU'),
                                    );
                                }}>
                                {AppContext.model.getValue('ib6Hdr.discrepancyCount')}
```
AFTER (ADA compliant):
```jsx
                        </UX>
                    </UX>
                </UX>
                <UX type="row" className="ux-col-xl-12 w-100">
                    <UX type="column" className="col-6 ux-col-lg-4 ux-col-md-4 pl-0">
                        <UX type="row">
                            <UX type="para" id="discrepanciesLbl" labelKey="discrepancies" className="kv-label mt-0 focus"></UX>
                            <UX
                                id="discrepanciesCount"
                                type="hyperLink"
                                aria-labelledby="discrepanciesLbl discrepanciesCount"
                                className="font-weight-bold ml-2 kv-value focus pl-2"
                                click={() => {
                                    handleDiscrepancyClick(
                                        AppContext.model.getValue('ib6Hdr.ib6HdrNU'),
                                    );
                                }}>
                                {AppContext.model.getValue('ib6Hdr.discrepancyCount')}
```

---

## ADA FIX (hyperLink) from app/src/Pages/Revenue/Workflow/WorkflowSearch/#Index.root.jsx
BEFORE:
```jsx
                    const hasData = AppContext.model.getValue('workflowSearchResults')?.length > 0;
                    if (AppContext.model.getValue('categoryCode') === 'BBAM' && AppContext.model.getValue('processCd') === 'BAMA') {
                        return <UX type="section" sectionType="span" labelKey="selectlbl"></UX>
                    } else if (!hasData) {
                        return <span>{Util.getLabelValue('selectlbl')}</span>;
                    } else {
                        return (AppContext.model.getValue("isEverythingSelected") ? <UX type="hyperLink" id="selectall" className="selectallheader" ariaLabel="Unselect all" role="button">UnSelect all</UX> : <UX type="hyperLink" className="selectallheader" ariaLabel="select all" id="selectall" role="button">Select all</UX>)
                    }
                }
                // selectionHeaderRenderer: () =>
                //     Util.getLabelValue(component.attributes?.selectLabelKey),
            };
        }
```
AFTER (ADA compliant):
```jsx
                    const hasData = AppContext.model.getValue('workflowSearchResults')?.length > 0;
                    if (AppContext.model.getValue('categoryCode') === 'BBAM' && AppContext.model.getValue('processCd') === 'BAMA') {
                        return <UX type="section" sectionType="span" labelKey="selectlbl"></UX>
                    } else if (!hasData) {
                        return <span>{Util.getLabelValue('selectlbl')}</span>;
                    } else {
                        return (AppContext.model.getValue("isEverythingSelected") ? <UX type="hyperLink" id="selectall" className="selectallheader" ariaLabel="Unselect all" click={(e) => {
                            selectallfocus(e);
                        }} role="button">UnSelect all</UX> : <UX type="hyperLink" className="selectallheader" ariaLabel="select all" id="selectall"
                            click={(e) => {
                                selectallfocus(e);
                            }}
                            role="button">Select all</UX>)
                    }
                }
                // selectionHeaderRenderer: () =>
                //     Util.getLabelValue(component.attributes?.selectLabelKey),
            };
        }
```

---

## ADA FIX (hyperLink) from app/src/Pages/Revenue/Workflow/WorkflowSearch/#Index.root.jsx
BEFORE:
```jsx
                    const hasData = AppContext.model.getValue('workflowSearchResults')?.length > 0;
                    if (AppContext.model.getValue('categoryCode') === 'BBAM' && AppContext.model.getValue('processCd') === 'BAMA') {
                        return <UX type="section" sectionType="span" labelKey="selectlbl"></UX>
                    } else if (!hasData) {
                        return <span>{Util.getLabelValue('selectlbl')}</span>;
                    } else {
                        return (AppContext.model.getValue("isEverythingSelected") ? <UX type="hyperLink" id="selectall" className="selectallheader" ariaLabel="Unselect all checkboxes" role="button">UnSelect all</UX> : <UX type="hyperLink" className="selectallheader" ariaLabel="select all checkboxes" id="selectall" role="button">Select all</UX>)
                    }
                }
                // selectionHeaderRenderer: () =>
                //     Util.getLabelValue(component.attributes?.selectLabelKey),
            };
        }
```
AFTER (ADA compliant):
```jsx
                    const hasData = AppContext.model.getValue('workflowSearchResults')?.length > 0;
                    if (AppContext.model.getValue('categoryCode') === 'BBAM' && AppContext.model.getValue('processCd') === 'BAMA') {
                        return <UX type="section" sectionType="span" labelKey="selectlbl"></UX>
                    } else if (!hasData) {
                        return <span>{Util.getLabelValue('selectlbl')}</span>;
                    } else {
                        return (AppContext.model.getValue("isEverythingSelected") ? <UX type="hyperLink" id="selectall" className="selectallheader" ariaLabel="Unselect all" role="button">UnSelect all</UX> : <UX type="hyperLink" className="selectallheader" ariaLabel="select all" id="selectall" role="button">Select all</UX>)
                    }
                }
                // selectionHeaderRenderer: () =>
                //     Util.getLabelValue(component.attributes?.selectLabelKey),
            };
        }
```

---

## ADA FIX (hyperLink) from app/src/Pages/ViewAndMaintain/PaymentSummary/PaymentSummary.jsx
BEFORE:
```jsx
        await this.bankDetails(selectedRow);
        AppContext.model.setValue('showRequestReplacementModal', true);
        AppContext.model.setValue('showElementpopup', false);
    };

    paymentModal = (index, row) => {
            return (
                row.paymentID ?
                    <UX
                        id={`viewReportingUnit_${row.$id}`}
                        type="hyperLink"
                        role="button"
                        ariaLabel={row.paymentID + ' ' + Util.getLabelValue('ViewPaymentsAriaLbl')}
                        className="editduapgm-link-color"
                        click={() => {
                            this.selectedRow(row);
                        }}
                    > {row.paymentID}
                    </UX> : Util.getLabelValue('NotApplicable')
            );
    };

    effBgnDt = (index, row) => {
        if (row.effBeginDate !== null) {
            return (
                row.effBeginDate ?
```
AFTER (ADA compliant):
```jsx
        await this.bankDetails(selectedRow);
        AppContext.model.setValue('showRequestReplacementModal', true);
        AppContext.model.setValue('showElementpopup', false);
    };

    paymentModal = (index, row) => {
        return (
            row.paymentID ?
                <UX
                    id={`viewReportingUnit_${row.$id}`}
                    type="hyperLink"
                    role="button"
                    ariaLabel={row.paymentID + ' ' + Util.getLabelValue('ViewPaymentsAriaLbl')}
                    className="editduapgm-link-color"
                    click={() => {
                        this.selectedRow(row);
                    }}
                > {row.paymentID}
                </UX> : Util.getLabelValue('NotApplicable')
        );
    };

    effBgnDt = (index, row) => {
        if (row.effBeginDate !== null) {
            return (
                row.effBeginDate ?
```

---

## ADA FIX (hyperLink) from app/src/Pages/ViewAndMaintain/PaymentSummary/PaymentSummary.jsx
BEFORE:
```jsx
            return (
                row.paymentID ?
                    <UX
                        id={`viewReportingUnit_${row.$id}`}
                        type="hyperLink"
                        role="button"
                        ariaLabel={row.paymentID + ' ' + Util.getLabelValue('PaymentDetails')}
                        className="editduapgm-link-color"
                        click={() => {
                            this.selectedRow(row);
                        }}
                    > {row.paymentID}
                    </UX> : Util.getLabelValue('NotApplicable')
```
AFTER (ADA compliant):
```jsx
            return (
                row.paymentID ?
                    <UX
                        id={`viewReportingUnit_${row.$id}`}
                        type="hyperLink"
                        role="button"
                        ariaLabel={row.paymentID + ' ' + Util.getLabelValue('ViewPaymentsAriaLbl')}
                        className="editduapgm-link-color"
                        click={() => {
                            this.selectedRow(row);
                        }}
                    > {row.paymentID}
                    </UX> : Util.getLabelValue('NotApplicable')
```

---

## ADA FIX (hyperLink) from app/src/Pages/ViewAndMaintain/PaymentSummary/PaymentSummary.jsx
BEFORE:
```jsx
            return (row.hasOP ?
                <UX
                    type="hyperLink"
                    className="editduapgm-link-color"
                    click={() => {
                        this.navigateToOverPayment(row);
                    }}>
                    {' '}
                    {row.hasOP}
                </UX>
                : Util.getLabelValue('NotApplicable')
            );
        } else {
            return (
                <UX type="section" sectionType="span">
                    {' '}
                    {row.hasOP}
                </UX>
            );
        }
    };
```
AFTER (ADA compliant):
```jsx
            return (row.hasOP ?
                <UX
                    type="hyperLink"
                    className="editduapgm-link-color"
                    click={() => {
                        this.navigateToOverPayment(row);
                    }}
                    ariaLabel={Util.getLabelValue('overPaymentDtlsAriaLbl')}
                    >
                    {' '}
                    {row.hasOP}
                </UX>
                : Util.getLabelValue('NotApplicable')
            );
        } else {
            return (
                <UX type="section" sectionType="span" ariaLabel ={appConstants.nodesc}>
                    {' '}
                    {row.hasOP}
                </UX>
            );
        }
    };
```

---

## ADA FIX (hyperLink) from app/src/Pages/ViewAndMaintain/PaymentSummary/PaymentSummary.jsx
BEFORE:
```jsx
            return (
                row.paymentID ?
                    <UX
                        id={`viewReportingUnit_${row.$id}`}
                        type="hyperLink"
                        role="button"
                        arialabelledby={`paymentdetailsid_${row.$id}`}
                        className="editduapgm-link-color"
                        click={() => {
                            this.selectedRow(row);
                        }}>
                        <UX
                            className="sr-only"
                            type="label"
                            ariaLabel={Util.getLabelValue('PaymentDetails') + ' ' + appConstants.opensamodal}
                            labelKey="PaymentDetails"
                            id={`paymentdetailsid_${row.$id}`}></UX>

                        {row.paymentID}
                    </UX> : Util.getLabelValue('NotApplicable')
            );
    };

    effBgnDt = (index, row) => {
        if (row.effBeginDate !== null) {
```
AFTER (ADA compliant):
```jsx
            return (
                row.paymentID ?
                    <UX
                        id={`viewReportingUnit_${row.$id}`}
                        type="hyperLink"
                        role="button"
                        ariaLabel={row.paymentID + ' ' + Util.getLabelValue('PaymentDetails')}
                        className="editduapgm-link-color"
                        click={() => {
                            this.selectedRow(row);
                        }}
                    > {row.paymentID}
                    </UX> : Util.getLabelValue('NotApplicable')
            );
    };

    effBgnDt = (index, row) => {
        if (row.effBeginDate !== null) {
```

---

## ADA FIX (hyperLink) from app/src/Pages/DUA/AnnualIncomeTaxForm/#index.root.jsx
BEFORE:
```jsx
            tif: 'image/tiff',
            bmp: 'image/bmp',
        };
        return mimeTypes[extension] || 'application/pdf';
    };

    const View = (column, row, index) => {
        return (
            <UX
                id={`viewReporting_${row.$id}`}
                type="hyperLink"
                ariaDescribedby="openstabid"
                click={() => {
                    ViewDocument(row);
                }}>
                {'View'}
            </UX>
        );
    };

    const ViewDocument = async (index) => {
        try {
```
AFTER (ADA compliant):
```jsx
            tif: 'image/tiff',
            bmp: 'image/bmp',
        };
        return mimeTypes[extension] || 'application/pdf';
    };


    const View = (column, row, index) => {
        return (
            <UX
                id={`viewReporting_${row.$id}`}
                type="hyperLink"
                labelKey="view"
                ariaLabel={`${Util.getLabelValue('view')} ${Util.getLabelValue('docTitle')} ${row.docName || ''}`.trim()}
                ariaDescribedby="openstabid"
                click={() => {
                    ViewDocument(row);
                }}>
            </UX>
        );
    };

    const ViewDocument = async (index) => {
        try {
```

---

## ADA FIX (hyperLink) from app/src/Pages/Revenue/EmployerHome/#Index.root.jsx
BEFORE:
```jsx
            </UX>
            <UX type="column" className="text-right expandclass d-flex justify-content-end">
                <UX
                    selector="#tpaTooltip"
                    position="top"
                    type="tooltip"
                    tooltipIcon="fa fa-info-circle">
                    <UX type="section" labelKey="tpaTooltip"></UX>
                </UX>
                <UX type="section" id={`TPA - ${stateId}`} sectionType="span" className="align-self-center tooltipmanipulation">
                    <UX
                        type="hyperLink"
                        id="TPAtooltip"
```
AFTER (ADA compliant):
```jsx
            </UX>
            <UX type="column" className="text-right expandclass d-flex justify-content-end">
                <UX
                    selector="#tpaTooltip"
                    position="top"
                    type="tooltip"
                    tooltipIcon="fa fa-info-circle"
                    ariaLabel={ Util.getLabelValue('tooltiplabel')}
                    >
                    <UX type="section" labelKey="tpaTooltip"></UX>
                </UX>
                <UX type="section" id={`TPA - ${stateId}`} sectionType="span" className="align-self-center tooltipmanipulation">
                    <UX
                        type="hyperLink"
                        id="TPAtooltip"
```

---

## ADA FIX (hyperLink) from app/src/Pages/Revenue/WageDetail/AdjustWages/AdjustWages.jsx
BEFORE:
```jsx
        }
    }
    headerFormatter() {
        return (
            <UX type="section" sectionType="span">
                <UX type="hyperLink" id="selectall" role="button" className="selectallbutton" labelKey="selectall"></UX>
                <UX linkWith="selectall" position="bottom" type="tooltip" labelKey="adjustrecordsmorethan100" wraperclassName="pl-2"></UX>
            </UX>

        )
    }

    formatunit = (colData, rowData, index) => {
```
AFTER (ADA compliant):
```jsx
        }
    }
    headerFormatter() {
        return (
            <UX type="section" sectionType="span">
                <UX type="hyperLink" id="selectall" role="button" className="selectallbutton" labelKey="selectall"></UX>
                <UX linkWith="selectall" position="bottom" type="tooltip" 
                 ariaLabel={ Util.getLabelValue('tooltiplabel')}
                labelKey="adjustrecordsmorethan100" wraperclassName="pl-2"></UX>
            </UX>

        )
    }

    formatunit = (colData, rowData, index) => {
```

---

## ADA FIX (hyperLink) from app/src/Pages/RTAA/Certification/#index.root.jsx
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

## ADA FIX (hyperLink) from app/src/Pages/OverpaymentPenalties/#index.root.jsx
BEFORE:
```jsx
                else {
                    AppContext.model.setValue("isEverythingSelected", true)
                    return AppContext.model.getValue('overpaymentPenalties').map(r => r.typeCD);
                }
            },
            selectionHeaderRenderer: ({ mode, checked, indeterminate }) => {
                return (AppContext.model.getValue("isEverythingSelected") ? <UX type="hyperLink" id="selectall" ariaLabel={Util.getLabelValue('unselectallcheckbox')} role="button">{Util.getLabelValue('unselectall')}</UX> : <UX type="hyperLink" ariaLabel={Util.getLabelValue('selectallcheckbox')} id="selectall" role="button">{Util.getLabelValue('selectall')}</UX>)
            }
        },
        pagination: {
            options: {
                disablePageTitle: true,
                showTotal: true,
```
AFTER (ADA compliant):
```jsx
                else {
                    AppContext.model.setValue("isEverythingSelected", true)
                    return AppContext.model.getValue('overpaymentPenalties').map(r => r.typeCD);
                }
            },
            selectionHeaderRenderer: ({ mode, checked, indeterminate }) => {
                return (AppContext.model.getValue("isEverythingSelected") ? <UX type="hyperLink" id="selectall" ariaLabel={Util.getLabelValue('unselectallcheckbox')} role="button">{Util.getLabelValue('unselectall')}</UX> : <UX type="hyperLink" ariaLabel={Util.getLabelValue('selectallcheckbox')} id="selectall" role="button">Select</UX>)
            }
        },
        pagination: {
            options: {
                disablePageTitle: true,
                showTotal: true,
```

---

## ADA FIX (hyperLink) from app/src/Pages/ManageRepayments/RedistributePaymentDetails/#index.root.jsx
BEFORE:
```jsx
                else {
                    AppContext.model.setValue("isEverythingSelected", true)
                    return AppContext.model.getValue('redistributePayments').map(r => r.overpaymentId);
                }
            },
            selectionHeaderRenderer: ({ mode, checked, indeterminate }) => {
                return (AppContext.model.getValue("isEverythingSelected") ? <UX type="hyperLink" id="selectall" ariaLabel={Util.getLabelValue('unselectcheckbox')} role="button" labelKey="unselect"></UX> : <UX type="hyperLink" ariaLabel={Util.getLabelValue('selectcheckbox')} id="selectall" role="button" labelKey="select"></UX>)
            }
        },
        pagination: {
            options: {
                disablePageTitle: true,
                showTotal: true,
```
AFTER (ADA compliant):
```jsx
                else {
                    AppContext.model.setValue("isEverythingSelected", true)
                    return AppContext.model.getValue('redistributePayments').map(r => r.overpaymentId);
                }
            },
            selectionHeaderRenderer: ({ mode, checked, indeterminate }) => {
                return (AppContext.model.getValue("isEverythingSelected") ? <UX type="hyperLink" id="selectall" role="button" labelKey="unselect"></UX> : <UX type="hyperLink" id="selectall" role="button" labelKey="select"></UX>)
            }
        },
        pagination: {
            options: {
                disablePageTitle: true,
                showTotal: true,
```

---

## ADA FIX (hyperLink) from app/src/Pages/EmployerCertification/WorkshareMissedWeekCertification/#Index.root.jsx
BEFORE:
```jsx
                setTimeout(() => {
                    const selectAllLink = document.getElementById('selectall');
                    if (selectAllLink) {
                        selectAllLink.focus();
                    }
                }, 0);
                
                return newSelect ? modelRows.map(r => r.$id) : [];
                
            },
            selectionHeaderRenderer: ({ mode, checked, indeterminate }) => {
                return (AppContext.model.getValue("isEverythingSelected") 
                    ? <UX type="hyperLink"  id="selectall" className="selectall" tabIndex="0" ariaLabel={Util.getLabelValue('unselectallcheckbox')} role="button">{Util.getLabelValue('unselectall')}</UX> 
                    : <UX type="hyperLink" ariaLabel={Util.getLabelValue('selectallcheckbox')} tabIndex="0" id="selectall" className="selectall" role="button">{Util.getLabelValue('selectall')}</UX>)
            }
        },
        pagination: {
            options: {
                disablePageTitle: true,
```
AFTER (ADA compliant):
```jsx
                setTimeout(() => {
                    const selectAllLink = document.getElementById('selectall');
                    if (selectAllLink) {
                        selectAllLink.focus();
                    }
                }, 0);

                return newSelect ? modelRows.map(r => r.$id) : [];

            },
            selectionHeaderRenderer: ({ mode, checked, indeterminate }) => {
                return (AppContext.model.getValue("isEverythingSelected")
                    ? <UX type="hyperLink" id="selectall" className="selectall" tabIndex="0" ariaLabel={Util.getLabelValue('unselectallcheckbox')} role="button">{Util.getLabelValue('unselectall')}</UX>
                    : <UX type="hyperLink" ariaLabel={Util.getLabelValue('selectallcheckbox')} tabIndex="0" id="selectall" className="selectall" role="button">{Util.getLabelValue('selectall')}</UX>)
            }
        },
        pagination: {
            options: {
                disablePageTitle: true,
```

---

## ADA FIX (hyperLink) from app/src/Pages/EmployerCertification/WorkshareMissedWeekCertification/#Index.root.jsx
BEFORE:
```jsx
                        selectAllLink.focus();
                    }
                }, 0);
                return newSelect ? modelRows.map(r => r.$id) : [];
            },
            selectionHeaderRenderer: ({ mode, checked, indeterminate }) => {
                return (AppContext.model.getValue("isEverythingSelectedForSelected")    
                    ? <UX type="hyperLink"  id="select_all" className="select_all" tabIndex="0" ariaLabel={Util.getLabelValue('unselectallcheckbox')} role="button">{Util.getLabelValue('unselectall')}</UX> 
                    : <UX type="hyperLink" ariaLabel={Util.getLabelValue('selectallcheckbox')} tabIndex="0" id="select_all" className="select_all" role="button">{Util.getLabelValue('selectall')}</UX>)
            }
        },
        pagination: {
            options: {
                disablePageTitle: true,
```
AFTER (ADA compliant):
```jsx
                        selectAllLink.focus();
                    }
                }, 0);
                return newSelect ? modelRows.map(r => r.$id) : [];
            },
            selectionHeaderRenderer: ({ mode, checked, indeterminate }) => {
                return (AppContext.model.getValue("isEverythingSelectedForSelected")
                    ? <UX type="hyperLink" id="select_all" className="select_all" tabIndex="0" ariaLabel={Util.getLabelValue('unselectallcheckbox')} role="button">{Util.getLabelValue('unselectall')}</UX>
                    : <UX type="hyperLink" ariaLabel={Util.getLabelValue('selectallcheckbox')} tabIndex="0" id="select_all" className="select_all" role="button">{Util.getLabelValue('selectall')}</UX>)
            }
        },
        pagination: {
            options: {
                disablePageTitle: true,
```

---

## ADA FIX (hyperLink) from app/src/Pages/ViewAndMaintain/PaymentSummary/PaymentSummary.jsx
BEFORE:
```jsx
        } else {
            return (
                row.paymentID ?
                    <UX
                        id={`viewReportingUnit_${row.$id}`}
                        type="hyperLink"
                        arialabelledby={`paymentdetailsid_${row.$id}`}
                        className="editduapgm-link-color"
                        click={() => {
                            this.selectedRow(row);
                        }}>
                        <UX
                            className="sr-only"
                            type="label"
                            labelKey="PaymentDetails"
                            id={`paymentdetailsid_${row.$id}`}></UX>

                        {row.paymentID}
                    </UX> : Util.getLabelValue('NotApplicable')
            );
```
AFTER (ADA compliant):
```jsx
        } else {
            return (
                row.paymentID ?
                    <UX
                        id={`viewReportingUnit_${row.$id}`}
                        type="hyperLink"
                        role="button"
                        arialabelledby={`paymentdetailsid_${row.$id}`}
                        className="editduapgm-link-color"
                        click={() => {
                            this.selectedRow(row);
                        }}>
                        <UX
                            className="sr-only"
                            type="label"
                            ariaLabel={Util.getLabelValue('PaymentDetails') + ' ' + appConstants.opensamodal}
                            labelKey="PaymentDetails"
                            id={`paymentdetailsid_${row.$id}`}></UX>

                        {row.paymentID}
                    </UX> : Util.getLabelValue('NotApplicable')
            );
```

---

## ADA FIX (hyperLink) from app/src/Pages/Benefits/NonMonetary/Advocacy/AdvocacyInvoice/Index.jsx
BEFORE:
```jsx
                            <UX type="column" className="pl-2 ml-2 mt-3">
                                <UX
                                    type="hyperLink"
                                    postIconClass="fas fa-plus"
                                    mode="secondary"
                                    labelKey="add"
                                    ariaLabel={Util.getLabelValue('add') + ' ' + Util.getLabelValue('notes')  + ' ' + appConstant.opensamodal}
                                    click={showAddNotes}></UX>
                            </UX>
                        </UX>
                        <UX
                            id="notes"
                            col-data-keys="createUser,noteText,createDT"
```
AFTER (ADA compliant):
```jsx
                            <UX type="column" className="pl-2 ml-2 mt-3">
                                <UX
                                    type="hyperLink"
                                    postIconClass="fas fa-plus"
                                    mode="secondary"
                                    labelKey="add"
                                    ariaLabel={Util.getLabelValue('add') + ' ' + Util.getLabelValue('notes') + ' ' + appConstant.opensamodal}
                                    click={showAddNotes}></UX>
                            </UX>
                        </UX>
                        <UX
                            id="notes"
                            col-data-keys="createUser,noteText,createDT"
```

---

## ADA FIX (hyperLink) from app/src/Pages/Benefits/Claims/MainProgramSearch/#index.root.jsx
BEFORE:
```jsx

    const editDuaPgmData = (colData, rowData, index) => (
        <UX
            id={`editDuaPgmData${rowData.$id}`}
            className="editduapgm-link-color mb-0"
            type="hyperLink"
            ariaLabel={`Program Name: ${rowData.prgmName}`}
            click={() => {
                AppContext.model.setValue('duaProgramViewModel.ProgramId', rowData.prgmId);
                AppContext.model.setValue('duaProgramViewModel.prgmName', rowData.prgmName);
                AppContext.model.setValue('duaProgramViewModel.prgmDesc', rowData.prgmDesc);
                AppContext.model.setValue('duaProgramViewModel.prgmStatusCD', rowData.prgmStatusCD);
                let canEdit = true;
```
AFTER (ADA compliant):
```jsx

    const editDuaPgmData = (colData, rowData, index) => (
        <UX
            id={`editDuaPgmData${rowData.$id}`}
            className="editduapgm-link-color mb-0"
            type="hyperLink"
            click={() => {
                AppContext.model.setValue('duaProgramViewModel.ProgramId', rowData.prgmId);
                AppContext.model.setValue('duaProgramViewModel.prgmName', rowData.prgmName);
                AppContext.model.setValue('duaProgramViewModel.prgmDesc', rowData.prgmDesc);
                AppContext.model.setValue('duaProgramViewModel.prgmStatusCD', rowData.prgmStatusCD);
                let canEdit = true;
```

---

## ADA COMPLIANT PATTERN (hyperLink) from tops\src\Pages\Top\Claimant\WeeklyUnprocessableFiles\#Index.root.jsx
```jsx
<UX
                type="hyperLink"
                mode="default"
                className="btn-block"
                showIf={Utility.stringIsNullOrEmpty(row.fileLink)}
                labelKey="btnopenlink"
                ariaLabel={Util.getLabelValue('btnopenlink') + ' ' + Util.getLabelValue('openstab')}
                click={() => {
                    downloadFile(row);
                }}
            />
```

---

## ADA COMPLIANT PATTERN (hyperLink) from app\src\UXModule\DownloadFile\DownloadFile.jsx
```jsx
<UX type="hyperLink" mode="primary" click={() => downloadFileClick()} labelKey={props.label}
                ariaLabel={props.ariaLabel}
                ariaDescribedby={props.ariaDescribedby}>
```

---

## ADA COMPLIANT PATTERN (hyperLink) from app\src\UXModule\ExperianAutoComplete\ExperianAutoComplete.jsx
```jsx
<UX
                        ref={enterManuallyRef}
                        showIf={invalidSearch || showManuallyEnter || otherCountrySearch}
                        type="hyperLink"
                        role="button"
                        tabIndex="0"
                        ariaDescribedby="enterAddressManuallyDesc"
                        className="text-decoration-none font-weight-bold ml-0"
                        onKeyDown={handleEnterManuallyKeyDown}
                        mode="primary"
                        preIconClass="fas fa-pen pl-1"
                        click={() => {
                            setShowManuallyEnter(true);
                            showAddressModal(true);
                        }}>
```

---

## ADA COMPLIANT PATTERN (hyperLink) from app\src\Pages\AppealReqInfo\#index.root.jsx
```jsx
<UX
                type="hyperLink"
                click={(e) => {
                    e.preventDefault();
                    viewFile(index);
                }}
                ariaDescribedby="openstabid"
                ariaLabel={Util.getLabelValue('view') + ' ' + row.fileName}
                arialabel={Util.getLabelValue('view') + ' ' + row.fileName}>
```

---

## ADA COMPLIANT PATTERN (hyperLink) from app\src\Pages\FFUploadDocument\FFUploadDocumentBody.jsx
```jsx
<UX
                type="hyperLink"
                click={(e) => {
                    e.preventDefault();
                    viewFile(index);
                }}
                ariaDescribedby="openstabid"
                ariaLabel={Util.getLabelValue('view') + ' ' + row.fileName}>
```

---

## ADA COMPLIANT PATTERN (hyperLink) from app\src\Pages\IB6StateSummaryAndDetails\#index.root.jsx
```jsx
<UX
                id={`ssn-${rowData.id}`}
                type="hyperLink"
                ariaLabel={Util.getLabelValue('ssnlbl') + " " + AppContext.model.getValue('ib6SearchResult[0].iB6DtlViewModels.ssn')}
                click={() => {
                    navigateToIB6PaperBIll(rowData);
                }}>
```

---

## ADA COMPLIANT PATTERN (hyperLink) from app\src\Pages\IB6StateSummaryAndDetails\#index.root.jsx
```jsx
<UX
                                id="discrepanciesCount"
                                type="hyperLink"
                                ariaLabel={Util.getLabelValue('discrepancies') + ' ' + AppContext.model.getValue('ib6Hdr.discrepancyCount')}
                                className="font-weight-bold ml-2 kv-value focus pl-2"
                                click={() => {
                                    handleDiscrepancyClick(
                                        AppContext.model.getValue('ib6Hdr.ib6HdrNU'),
                                    );
                                }}>
```

---

## ADA COMPLIANT PATTERN (hyperLink) from app\src\Pages\InitialClaims\InitialClaims.jsx
```jsx
<UX
                id={`fileOnline${row.iNetInfo}`}
                className="mb-0"
                type="hyperLink"
                ariaLabel={`${Util.getLabelValue('Fileonlinehdr')} ${row.description || ''}`}
                ariaDescribedby="openstabid"
                click={() => {
                    this.urlOpen(row.iNetInfo);
                }}>
```

---

## ADA COMPLIANT PATTERN (hyperLink) from app\src\Pages\MultiClaimantFactFindingSummary\MultiClaimantFactFindingSummary.jsx
```jsx
<UX type="hyperLink" id="selectall" className="noUnderLine" role="button" labelKey="selectAll" >
```

---

## ADA COMPLIANT PATTERN (hyperLink) from app\src\Pages\MultiClaimantFactFindingSummary\MultiClaimantFactFindingSummary.jsx
```jsx
<UX
                    id={`actionoutstanding${row.$id}`}
                    type="hyperLink"
                    showIf={row.enableCancel}
                    ariaLabel="cancel open a dialog"
                    role="button"
                    click={() => {
                        this.actionCancelClick(row);
                    }}>
```

---

## ADA COMPLIANT PATTERN (hyperLink) from app\src\Pages\OverpaymentHistory\#index.root.jsx
```jsx
<UX
                                                        type="hyperLink"
                                                        labelKey="herelink"
                                                        ariaLabelledby="selectid herelinkid toviewoneid"
                                                        click={hyperlinkPay}>
```

---

## ADA COMPLIANT PATTERN (hyperLink) from app\src\Pages\OverpaymentHistory\#index.root.jsx
```jsx
<UX
                                                        type="hyperLink"
                                                        labelKey="herelink"
                                                        ariaLabelledby="selectthreeid herelinkid toviewtwoid"
                                                        click={hyperlink3}>
```

---

## ADA COMPLIANT PATTERN (hyperLink) from app\src\Pages\OverpaymentHistory\#index.root.jsx
```jsx
<UX
                                                        type="hyperLink"
                                                        labelKey="herelink"
                                                        ariaLabelledby="selecttwoid herelinkid toviewthreeid"
                                                        click={hyperlink2}>
```

---

## ADA COMPLIANT PATTERN (hyperLink) from app\src\Pages\OverpaymentHistory\#index.root.jsx
```jsx
<UX
                                                        type="hyperLink"
                                                        labelKey="herelink"
                                                        ariaLabelledby="selectfourid herelinkid toviewfourid"
                                                        click={hyperlink4}>
```

---

## ADA COMPLIANT PATTERN (hyperLink) from app\src\Pages\OverpaymentPenalties\#index.root.jsx
```jsx
<UX type="hyperLink" id="selectall" ariaLabel={Util.getLabelValue('unselectallcheckbox')} role="button">
```

---

## ADA COMPLIANT PATTERN (hyperLink) from app\src\Pages\OverpaymentPenalties\#index.root.jsx
```jsx
<UX type="hyperLink" ariaLabel={Util.getLabelValue('selectallcheckbox')} id="selectall" role="button">
```

---

## ADA COMPLIANT PATTERN (hyperLink) from app\src\Pages\ProtestRequest\#index.root.jsx
```jsx
<UX
            id={`View_${index.fileSize}`}
            type="hyperLink"
            click={() => viewFile(index.fileName)}
            labelKey="view"
            ariaLabel={Util.getLabelValue('view') + ' ' + index.fileName + ' ' + Util.getLabelValue('openstab')}
        />
```

---

## ADA COMPLIANT PATTERN (hyperLink) from app\src\Pages\ViewPrelimInfo\ViewPrelimInfo.jsx
```jsx
<UX
                    id="gettingstartedstatementtwo_link"
                    type="hyperLink"
                    labelKey="gettingstartedstatementtwo"
                    role="button"
                    ariaLabel={Util.getLabelValue('gettingstartedstatementtwo') + ' ' + Util.getLabelValue('opensamodal')}
                    className="checkBoxTextAlign justify-content-center prelimCheckBox"
                    click={() => {
                        this.showGettingStartedModal();
                    }}>
```

---

## ADA COMPLIANT PATTERN (hyperLink) from app\src\Pages\ViewPrelimInfo\ViewPrelimInfo.jsx
```jsx
<UX
                    type="hyperLink"
                    labelKey="dataprivacyauth"
                    role="button"
                    ariaLabel={Util.getLabelValue('dataprivacyauth') + ' ' + Util.getLabelValue('opensamodal')}
                    className="checkBoxTextAlign justify-content-center prelimCheckBox"
                    click={() => {
                        this.showDataPrivacyModal();
                    }}>
```

---

## ADA COMPLIANT PATTERN (hyperLink) from app\src\Pages\WorkflowSearch\#index.root.jsx
```jsx
<UX
                                key={`ui-${column.dataKey}-${column.name}`}
                                type="hyperLink"
                                click={() => {
                                    navigateTo(
                                        column?.url
                                            ? column?.url
                                            : AppContext.model.getValue('extractedLinks')[
                                            rowData['QueueId']
                                            ] ?? '',
                                        { rowData }
                                    );
                                }}
                                ariaLabel={setHyperLinksAriaLabel(value)}>
```