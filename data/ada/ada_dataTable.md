# ADA examples for Lift <UX type="dataTable">

---

## ADA FIX (dataTable) from app/src/Pages/ClaimantHome/#Index.root.jsx
BEFORE:
```jsx
                            <UX
                                id="claimanthome-openIssueItems"
                                col-data-keys="typeCDDescription,effBeginDTDescription"
                                col-header-keys="issueitemName,createdDate"
                                datacollection="issuedtailstable"
                                emptymsg-key="Empty_message"
                                ariaLabelText={Util.getLabelValue('openIssueItem')}
                                hover={false}
                                keyfield="$id"
                                type="dataTable"
                                dataTableProps={dataTableComplete}
                                class="table"
                                striped={false}
```
AFTER (ADA compliant):
```jsx
                            <UX
                                id="claimanthome-openIssueItems"
                                col-data-keys="typeCDDescription,effBeginDTDescription"
                                col-header-keys="issueitemName,createdDate"
                                datacollection="issuedtailstable"
                                emptymsg-key="Empty_message"
                                ariaLabelText={Util.getLabelValue('claimanthomeOpenIssuesCaption')}
                                hover={false}
                                keyfield="$id"
                                type="dataTable"
                                dataTableProps={dataTableComplete}
                                class="table"
                                striped={false}
```

---

## ADA FIX (dataTable) from app/src/Pages/ClaimantHome/#Index.root.jsx
BEFORE:
```jsx
                            <UX
                                id="claimanthome-openWorkItem"
                                col-data-keys="processName,createdDt,status"
                                col-header-keys="workitemName,createdDate,status"
                                datacollection="openWorkitems"
                                emptymsg-key="Empty_message"
                                ariaLabelText={Util.getLabelValue('openWorkItems')}
                                hover={false}
                                keyfield="$id"
                                type="dataTable"
                                dataTableProps={dataTableComplete}
                                class="table"
                                striped={false}
```
AFTER (ADA compliant):
```jsx
                            <UX
                                id="claimanthome-openWorkItem"
                                col-data-keys="processName,createdDt,status"
                                col-header-keys="workitemName,createdDate,status"
                                datacollection="openWorkitems"
                                emptymsg-key="Empty_message"
                                ariaLabelText={Util.getLabelValue('claimanthomeOpenWorkItemsCaption')}
                                hover={false}
                                keyfield="$id"
                                type="dataTable"
                                dataTableProps={dataTableComplete}
                                class="table"
                                striped={false}
```

---

## ADA FIX (dataTable) from app/src/Pages/ClaimantHome/#Index.root.jsx
BEFORE:
```jsx
                            <UX
                                id="claimanthome-openIssueItems"
                                col-data-keys="typeCDDescription,effBeginDTDescription"
                                col-header-keys="issueitemName,createdDate"
                                datacollection="issuedtailstable"
                                emptymsg-key="Empty_message"
                                ariaLabelText={Util.getLabelValue('openIssueItems')}
                                hover={false}
                                keyfield="$id"
                                type="dataTable"
                                dataTableProps={dataTableComplete}
                                class="table"
                                striped={false}
```
AFTER (ADA compliant):
```jsx
                            <UX
                                id="claimanthome-openIssueItems"
                                col-data-keys="typeCDDescription,effBeginDTDescription"
                                col-header-keys="issueitemName,createdDate"
                                datacollection="issuedtailstable"
                                emptymsg-key="Empty_message"
                                ariaLabelText={Util.getLabelValue('openIssueItem')}
                                hover={false}
                                keyfield="$id"
                                type="dataTable"
                                dataTableProps={dataTableComplete}
                                class="table"
                                striped={false}
```

---

## ADA FIX (dataTable) from app/src/Pages/RTAA/RTAAInfo/Index.jsx
BEFORE:
```jsx
                        <UX type="header" size="2" labelKey="separatingempdetails"></UX>
                    </UX>
                </UX>
                <UX type="row">
                    <UX type="column" className="row-border-left">
                        <UX
                            col-data-keys="deleteIn,recSepEmp,sepRsn,sepDT,regHRRate,regHRWrkd,traEmprIn,empUnitID"
                            col-header-keys="deleteheader,lastsepemp,sepreason,sepdate,regularhryrate,regularhrsworked,traemp"
                            datacollection="1stModel"
                            emptymsg-key="Empty_message"
                            hover="false"
                            keyfield="$id"
                            type="dataTable"
                            pagination-size-per-page={appConstants.five}
                            pagination="default"
                            responsive
                            pagination-show-total="false"
                            className="table no-overflow"
                            striped={true}
                            bordered="true"
```
AFTER (ADA compliant):
```jsx
                        <UX type="header" size="2" labelKey="separatingempdetails"></UX>
                    </UX>
                </UX>
                <UX type="row">
                    <UX type="column" className="row-border-left">
                        <UX
                        id="separatingempdetails"
                            col-data-keys="deleteIn,recSepEmp,sepRsn,sepDT,regHRRate,regHRWrkd,traEmprIn,empUnitID"
                            col-header-keys="deleteheader,lastsepemp,sepreason,sepdate,regularhryrate,regularhrsworked,traemp"
                            datacollection="1stModel"
                            emptymsg-key="Empty_message"
                            hover="false"
                            keyfield="$id"
                            ariaLabelText={Util.getLabelValue('separatingempdetails')}
                            type="dataTable"
                            dataTableProps={dataTableComplete}
                            pagination="default"
                            responsive
                            pagination-show-total="false"
                            className="table no-overflow"
                            striped={true}
                            bordered="true"
```

---

## ADA FIX (dataTable) from app/src/Pages/RTAA/RTAAInfo/Index.jsx
BEFORE:
```jsx
                    <UX type="column" className="pl-0">
                        <UX type="header" size="2" labelKey="reemploymentdetails"></UX>
                    </UX>
                </UX>
                <UX type="row">
                    <UX type="column" className="row-border-left">
                        <UX
                            col-data-keys="reEmprName,reEmprAddr,fstDayWrkd,lstDayWrkd,regHRRate,regHRWrkd,fullEmpIn"
                            col-header-keys="reempname,reempaddress,firstdayworked,lastdayworked,regularhryrate,regularhrsworked,fullpartemp"
                            datacollection="2ndModel"
                            emptymsg-key="Empty_message"
                            hover="false"
                            keyfield="$id"
                            type="dataTable"
                            pagination-size-per-page={appConstants.five}
                            pagination="default"
                            responsive
                            pagination-show-total="false"
                            className="table no-overflow"
                            striped={true}
                            bordered="true"
```
AFTER (ADA compliant):
```jsx
                    <UX type="column" className="pl-0">
                        <UX type="header" size="2" labelKey="reemploymentdetails"></UX>
                    </UX>
                </UX>
                <UX type="row">
                    <UX type="column" className="row-border-left">
                        <UX 
                            id="reemploymentdetails"
                            col-data-keys="reEmprName,reEmprAddr,fstDayWrkd,lstDayWrkd,regHRRate,regHRWrkd,fullEmpIn"
                            col-header-keys="reempname,reempaddress,firstdayworked,lastdayworked,regularhryrate,regularhrsworked,fullpartemp"
                            datacollection="2ndModel"
                            emptymsg-key="Empty_message"
                            hover="false"
                            ariaLabelText={Util.getLabelValue('reemploymentdetails')}
                            keyfield="$id"
                            type="dataTable"
                            dataTableProps={dataTableComplete}
                            pagination="default"
                            responsive
                            pagination-show-total="false"
                            className="table no-overflow"
                            striped={true}
                            bordered="true"
```

---

## ADA FIX (dataTable) from app/src/Pages/ClaimantHome/#Index.root.jsx
BEFORE:
```jsx
                            <UX
                                id="claimanthome-openIssueItems"
                                col-data-keys="typeCDDescription,effBeginDTDescription"
                                col-header-keys="issueitemName,createdDate"
                                datacollection="issuedtailstable"
                                emptymsg-key="Empty_message"
                                hover={false}
                                keyfield="$id"
                                type="dataTable"
                                dataTableProps={dataTableComplete}
                                class="table"
                                striped={false}
```
AFTER (ADA compliant):
```jsx
                            <UX
                                id="claimanthome-openIssueItems"
                                col-data-keys="typeCDDescription,effBeginDTDescription"
                                col-header-keys="issueitemName,createdDate"
                                datacollection="issuedtailstable"
                                emptymsg-key="Empty_message"
                                ariaLabelText={Util.getLabelValue('openIssueItems')}
                                hover={false}
                                keyfield="$id"
                                type="dataTable"
                                dataTableProps={dataTableComplete}
                                class="table"
                                striped={false}
```

---

## ADA FIX (dataTable) from app/src/Pages/ClaimantHome/#Index.root.jsx
BEFORE:
```jsx
                            <UX
                                id="claimanthome-openWorkItem"
                                col-data-keys="processName,createdDt,status"
                                col-header-keys="workitemName,createdDate,status"
                                datacollection="openWorkitems"
                                emptymsg-key="Empty_message"
                                hover={false}
                                keyfield="$id"
                                type="dataTable"
                                dataTableProps={dataTableComplete}
                                class="table"
                                striped={false}
```
AFTER (ADA compliant):
```jsx
                            <UX
                                id="claimanthome-openWorkItem"
                                col-data-keys="processName,createdDt,status"
                                col-header-keys="workitemName,createdDate,status"
                                datacollection="openWorkitems"
                                emptymsg-key="Empty_message"
                                ariaLabelText={Util.getLabelValue('openWorkItems')}
                                hover={false}
                                keyfield="$id"
                                type="dataTable"
                                dataTableProps={dataTableComplete}
                                class="table"
                                striped={false}
```

---

## ADA COMPLIANT PATTERN (dataTable) from tops\src\Pages\Top\Employer\ViewErrors\#Index.root.jsx
```jsx
<UX
                            id="viewErrors"
                            col-data-keys="debtNumber,taxId,recordType,actionCode,errorCode,errorDescription,resolveStatus,resolveDT,fileErrorId"
                            col-default-headers="Debt Number,Tax ID Number,Record Type,Action Code,Error Code,Error Description,Resolved Flag,Resolve Date"
                            datacollection="viewErrors"
                            emptymsg-key="norecordsfoundcaption"
                            hover="false"
                            sortable-col-names="debtNumber,taxId,recordType,actionCode,errorCode,errorDescription,resolveStatus,"
                            keyfield="fileErrorId"
                            customContent={{
                                'Resolved Flag': RenderResolveCheckbox,
                                'Resolve Date': FormatrowDate,
                            }}
                            responsive={true}
                            type="dataTable"
                            className="table no-overflow"
                            pagination="default"
                            ariaLabelText="View TOP Errors"
                            pagination-size-per-page="15"
                            pagination-show-total={true}
                            dataTableProps={dataTableComplete}
                        />
```

---

## ADA COMPLIANT PATTERN (dataTable) from app\src\Pages\ClaimantHome\#Index.root.jsx
```jsx
<UX
                                        id="claimanthome-weeklycertificationdatatable-tabb"
                                        col-data-keys="rqstWkDt,paymentId,paymentDt,paymentAmount,pmtStatusDesc"
                                        col-header-keys="certificationweeklbl,paymentidlbl,paymentdatelbl,paymentamountlbl,statuslbl"
                                        datacollection="allWeek"
                                        emptymsg-key="Empty_message"
                                        ariaLabelText={Util.getLabelValue('claimanthomeWeeksAvailableCaption')}
                                        hover={false}
                                        keyfield="$id"
                                        customContent={{
                                            certificationweeklbl: CertificationWeek,
                                            paymentdatelbl: formattedDate,
                                            paymentamountlbl: formattedAmount,
                                            statuslbl: formattedStatus,
                                            paymentidlbl: formattedPaymentId,
                                        }}
                                        type="dataTable"
                                        class="table"
                                        striped={false}
                                        bordered={false}
                                        responsive="{true}">
```

---

## ADA COMPLIANT PATTERN (dataTable) from app\src\Pages\ClaimantHome\#Index.root.jsx
```jsx
<UX
                                        id="claimanthome-weeklycertificationdatatable-notstarted"
                                        col-data-keys="rqstWkDt,pmtStatusDesc"
                                        col-header-keys="certificationweeklbl,statuslbl"
                                        datacollection="pendWeek"
                                        emptymsg-key="Empty_message"
                                        ariaLabelText={Util.getLabelValue('claimanthomeWeeksAvailableCaption')}
                                        hover={false}
                                        keyfield="$id"
                                        customContent={{
                                            certificationweeklbl: CertificationWeek,
                                            statuslbl: formattedStatus,
                                        }}
                                        type="dataTable"
                                        class="table"
                                        striped={false}
                                        bordered={false}
                                        responsive="{true}">
```

---

## ADA COMPLIANT PATTERN (dataTable) from app\src\Pages\ClaimantHome\#Index.root.jsx
```jsx
<UX
                                id="claimanthome-openIssueItems"
                                col-data-keys="typeCDDescription,effBeginDTDescription"
                                col-header-keys="issueitemName,createdDate"
                                datacollection="issuedtailstable"
                                emptymsg-key="Empty_message"
                                ariaLabelText={Util.getLabelValue('claimanthomeOpenIssuesCaption')}
                                hover={false}
                                keyfield="$id"
                                type="dataTable"
                                dataTableProps={dataTableComplete}
                                class="table"
                                striped={false}
                                bordered={false}
                                pagination="default"
                                pagination-size-per-page="5"
                                pagination-show-total={
                                    AppContext.model.getValue('issuedtailstable') >
                                    Lift.Application.AppConstants.paginationRecordperPage
                                }
                                responsive="{true}">
```

---

## ADA COMPLIANT PATTERN (dataTable) from app\src\Pages\ClaimantHome\#Index.root.jsx
```jsx
<UX
                                id="claimanthome-openWorkItem"
                                col-data-keys="processName,createdDt,status"
                                col-header-keys="workitemName,createdDate,status"
                                datacollection="openWorkitems"
                                emptymsg-key="Empty_message"
                                ariaLabelText={Util.getLabelValue('claimanthomeOpenWorkItemsCaption')}
                                hover={false}
                                keyfield="$id"
                                type="dataTable"
                                dataTableProps={dataTableComplete}
                                class="table"
                                striped={false}
                                bordered={false}
                                responsive="{true}"
                                pagination="default"
                                pagination-size-per-page="5"
                                pagination-show-total={
                                    AppContext.model.getValue('openWorkitems') >
                                    Lift.Application.AppConstants.paginationRecordperPage
                                }>
```

---

## ADA COMPLIANT PATTERN (dataTable) from app\src\Pages\RTAA\RTAAInfo\Index.jsx
```jsx
<UX
                        id="tariningheader"
                        col-data-keys="startDate,endDate,type,name,petitionID"
                        col-header-keys="startdtlbl,enddatelbl,typelbl,namelbl,detailslbl"
                        datacollection="isTrainingAvailData"
                        keyfield="$id"
                        emptymsg-key="Empty_message"
                        hover="false"
                        type="dataTable"
                        labelKey="searchResults"
                        ariaLabelText={Util.getLabelValue('tariningheader')}
                        searchLabelText={Util.getLabelValue('search')}
                        class="table"
                        striped="{false}"
                        bordered="false"
                        responsive
                        dataTableProps={dataTableComplete}
                        pagination="default"
                        pagination-size-per-page="10"
                    />
```

---

## ADA COMPLIANT PATTERN (dataTable) from app\src\Pages\RTAA\RTAAInfo\Index.jsx
```jsx
<UX
                            id="separatingempdetails"
                            col-data-keys="deleteIn,recSepEmp,sepRsn,sepDT,regHRRate,regHRWrkd,traEmprIn,empUnitID"
                            col-header-keys="deleteheader,lastsepemp,sepreason,sepdate,regularhryrate,regularhrsworked,traemp"
                            datacollection="1stModel"
                            emptymsg-key="Empty_message"
                            hover="false"
                            keyfield="$id"
                            ariaLabelText={Util.getLabelValue('separatingempdetails')}
                            type="dataTable"
                            dataTableProps={dataTableComplete}
                            pagination="default"
                            responsive
                            pagination-show-total="false"
                            className="table no-overflow"
                            striped={true}
                            bordered="true"
                        />
```

---

## ADA COMPLIANT PATTERN (dataTable) from app\src\Pages\RTAA\RTAAInfo\Index.jsx
```jsx
<UX
                            id="reemploymentdetails"
                            col-data-keys="reEmprName,reEmprAddr,fstDayWrkd,lstDayWrkd,regHRRate,regHRWrkd,fullEmpIn"
                            col-header-keys="reempname,reempaddress,firstdayworked,lastdayworked,regularhryrate,regularhrsworked,fullpartemp"
                            datacollection="2ndModel"
                            emptymsg-key="Empty_message"
                            hover="false"
                            ariaLabelText={Util.getLabelValue('reemploymentdetails')}
                            keyfield="$id"
                            customContent={{
                                'lastdayworked': lastdayworked,
                            }}
                            type="dataTable"
                            dataTableProps={dataTableComplete}
                            pagination="default"
                            responsive
                            pagination-show-total="false"
                            className="table no-overflow"
                            striped={true}
                            bordered="true"
                        />
```

---

## ADA COMPLIANT PATTERN (dataTable) from app\src\Pages\Revenue\EmployerHome\#Index.root.jsx
```jsx
<UX type="dataTable" ariaLabelText="Associated TPA(s)"
                                            col-header-keys="tpaID,tpaName,tpaType,tpaServiceBeginDt,tpaServiceEndDt,role"
                                            col-data-keys="agentEmpr.agent.agentID,agentEmpr.agentNA,agentEmpr.orgTypeCD,agentEmpr.effBeginDT,agentEmpr.effEndDT,roleDescription"
                                            datacollection="tpaCollection" emptymsg-key="Empty_message" hover="{false}" keyfield="$id" class="table no-overflow" striped={false} bordered={false}
                                            responsive={true} header-formatter=''
                                            customContent=
                                            {{ tpaID: getTPATemplate, tpaServiceBeginDt: getTPABeginDate, tpaServiceEndDt: getTPAEndDate, role: roles }}
                                            customSortFunctions={{
                                                tpaServiceBeginDt: customDateSort,
                                                tpaServiceEndDt: customDateSort
                                            }}
                                            Pagination="default"
                                            pagination-show-total="true"
                                            pagination-size-per-page={Lift.Application.AppConstants.defaultNumberPerPage}
                                            dataTableProps={dataTableComplete} />
```

---

## ADA COMPLIANT PATTERN (dataTable) from app\src\Pages\Revenue\Workflow\DocumentManualIndexing\#Index.root.jsx
```jsx
<UX
                                    id="documentsearch"
                                    col-default-headers="Class,Document ID,Captured Date,P8Action,File"
                                    col-data-keys="Str1,Str2,Str3,Str4"
                                    datacollection="ManualIndexViewModel"
                                    emptymsg-key="norecordfound"
                                    hover={false}
                                    readOnlyMode={secureComp}
                                    keyfield="id"
                                    striped={false}
                                    bordered={false}
                                    responsive="true"
                                    type="dataTable"
                                    pagination="no"
                                    pagination-show-total={false}
                                    ariaLabelText="Document Indexing"
                                    className="table no-overflow middle-align-content border-top"
                                    customContent={{
                                        'File': actionLink,
                                        'Captured Date': recivedDateFormat,
                                    }}
                                    customSortFunctions={{
                                        'Captured Date': customDateSort
                                    }}
                                >
```

---

## ADA COMPLIANT PATTERN (dataTable) from app\src\Pages\Revenue\Workflow\IncomingPaperMail\#Index.root.jsx
```jsx
<UX
                                    id="incomingpapermail"
                                    col-default-headers="Class,Document ID,Captured Date,P8Action,File"
                                    col-data-keys="DOC_CLASS,Guid,ReceivedDt,P8Action"
                                    datacollection="ManualIndexViewModel"
                                    emptymsg-key="norecordfound"
                                    hover={false}
                                    readOnlyMode={secureComp}
                                    keyfield="id"
                                    striped={false}
                                    bordered={false}
                                    responsive="true"
                                    type="dataTable"
                                    pagination="no"
                                    pagination-show-total={false}
                                    ariaLabelText="Incoming Paper Mail"
                                    className="table no-overflow middle-align-content border-top"
                                    customContent={{
                                        'File': actionLink,
                                        'Captured Date': recivedDateFormat,
                                    }}
                                    customSortFunctions={{
                                        'Captured Date': customDateSort
                                    }}
                                >
```

---

## ADA COMPLIANT PATTERN (dataTable) from app\src\Pages\Revenue\ExperienceRating\AnnualRateParams2\SolvencyModal.jsx
```jsx
<UX
                            id="solvencyTable1"
                            col-data-keys="abc,solvencyTaxRate"
                            col-default-headers="ABC,Solvency Rate"
                            datacollection="solvencyRates.solvencyModelTable1"
                            emptymsg-key="Empty_message"
                            hover="false"
                            keyfield="$id"
                            type="dataTable"
                            labelKey="searchResults"
                            searchLabelText="Search"
                            ariaLabelText="Solvency Tax Rate"
                            striped={true}
                            responsive={true}
                            bordered={true}
                            class="table"
                            className="table no-overflow middle-align-content border-top"
                            customContent={{
                                ABC: formatABC,
                                'Solvency Rate': formatSolvencyRate,
                            }}
                        />
```

---

## ADA COMPLIANT PATTERN (dataTable) from app\src\Pages\Revenue\ExperienceRating\AnnualRateParams2\SolvencyModal.jsx
```jsx
<UX
                            id="solvency"
                            col-data-keys="abc,solvencyTaxRate"
                            col-default-headers="ABC,Solvency Rate"
                            datacollection="solvencyRates.solvencyModelTable2"
                            emptymsg-key="Empty_message"
                            hover="false"
                            keyfield="$id"
                            type="dataTable"
                            labelKey="searchResults"
                            searchLabelText="Search"
                            ariaLabelText="Solvency Tax Rate"
                            striped={true}
                            bordered={true}
                            responsive={true}
                            className="table no-overflow middle-align-content border-top"
                            customContent={{
                                ABC: formatABC,
                                'Solvency Rate': formatSolvencyRate,
                            }}
                        />
```

---

## ADA COMPLIANT PATTERN (dataTable) from app\src\Pages\Revenue\ExperienceRating\AnnualRateParams2\SolvencyModal.jsx
```jsx
<UX
                            id="solvency1"
                            col-data-keys="abc,solvencyTaxRate"
                            col-default-headers="ABC,Solvency Rate"
                            datacollection="solvencyRates.solvencyModelTable3"
                            emptymsg-key="Empty_message"
                            hover="false"
                            keyfield="$id"
                            type="dataTable"
                            labelKey="searchResults"
                            searchLabelText="Search"
                            ariaLabelText="Solvency Tax Rate"
                            striped={true}
                            className="table no-overflow middle-align-content border-top"
                            bordered={true}
                            responsive={true}
                            customContent={{
                                ABC: formatABC,
                                'Solvency Rate': formatSolvencyRate,
                            }}
                        />
```

---

## ADA COMPLIANT PATTERN (dataTable) from app\src\Pages\Revenue\BenefitChargeActivities\QuaterlySummary\Index.jsx
```jsx
<UX
                                id="quaterlySummaryData"
                                col-data-keys="RptYr,ContributoryChrg,ReimburseChrg,BenefitChrg"
                                col-header-keys="qtryrlbl,contributorylbl,reimbursablelbl,benefitlbl"
                                datacollection="quaterlySummaryData"
                                customContent={{
                                    qtryrlbl: Qtryrformat,
                                }}
                                emptymsg-key="Empty_message"
                                keyfield="$id"
                                type="dataTable"
                                ariaLabelText={Util.getLabelValue('bcquaterlysummarylbl')}
                                class="table no-overflow"
                                dataTableProps={dataTableComplete}
                                striped="{true}"
                                bordered="{true}"
                                responsive
                            />
```

---

## ADA COMPLIANT PATTERN (dataTable) from app\src\Pages\Revenue\AccountMaintenance\AnnualRateVerification\ReservedPaymentCreditModal.jsx
```jsx
<UX
                            id="abcTable"
                            col-data-keys="paymentNumber,paymentReceived,amount"
                            col-header-keys="paymentNU,recvdDt,amount"
                            datacollection="annualRateVerificationViewModel.abcDetails.annualRateVerificationPaymentsViewModel.reserverBalanacePaymentViewModel"
                            emptymsg-key="Empty_message"
                            hover="false"
                            keyfield="$id"
                            type="dataTable"
                            customSortFunctions={{
                                paymentNU: customSort,
                                recvdDt: customSort,
                                amount: customSort
                            }}
                            className='text-nowrap'
                            customContent={{
                                recvdDt: formatRecvdDt,
                                abcAmt: formatAmount
                            }}
                            striped={true}
                            responsive={true}
                            bordered="true"
                            ariaLabelText="Payment breakdown for computation period"
                            class="table"
                        />
```

---

## ADA COMPLIANT PATTERN (dataTable) from app\src\Pages\Revenue\AccountMaintenance\AnnualRateVerification\VoluntaryPaymentModal.jsx
```jsx
<UX
                            id="abcTable"
                            col-data-keys="paymentNumber,paymentReceived,amount"
                            col-header-keys="paymentNU,recvdDt,amount"
                            datacollection="annualRateVerificationViewModel.abcDetails.annualRateVerificationPaymentsViewModel.voluntaryContributionPaymentViewModel"
                            emptymsg-key="Empty_message"
                            hover="false"
                            keyfield="$id"
                            type="dataTable"
                            customSortFunctions={{
                                paymentNU: customSort,
                                recvdDt: customSort,
                                amount: customSort
                            }}
                            className='text-nowrap'
                            customContent={{
                                recvdDt: formatRecvdDt,
                                abcAmt: formatAmount
                            }}
                            striped={true}
                            responsive={true}
                            bordered="true"
                            ariaLabelText="Payment breakdown for computation period"
                            class="table"
                        />
```

---

## ADA COMPLIANT PATTERN (dataTable) from app\src\Pages\Revenue\AccountMaintenance\CalculateOrAdjustIndividualRate\ManualRateDataAdjustment\ABCModal.jsx
```jsx
<UX
                            id="abcTable"
                            col-data-keys="quarter,quarterEndDt,paymentRcvdDt,cbc,abc,totalpaid"
                            col-header-keys="Quarters,EndDt,RecvdDt,CBC,ABC,ABCCBC"
                            datacollection="paymentBreakdownViewModel"
                            emptymsg-key="Empty_message"
                            hover="false"
                            keyfield="$id"
                            type="dataTable"
                            customSortFunctions={{
                                CBC: customSort,
                                ABC: customSort,
                                ABCCBC: customSort,
                                EndDt: customDateSort,
                                RecvdDt: customDateSort
                            }}
                            className='text-nowrap'
                            customContent={{
                                EndDt: formatEndDt,
                                RecvdDt: formatRecvdDt,
                                CBC: formatCBC,
                                ABC: formatABC,
                                ABCCBC: sumABCCBC,
                            }}
                            striped={true}
                            responsive={true}
                            bordered="true"
                            ariaLabelText="Payment breakdown for computation period"
                            class="table"
                        />
```

---

## ADA COMPLIANT PATTERN (dataTable) from app\src\Pages\Revenue\AccountMaintenance\CalculateOrAdjustIndividualRate\ManualRateDataAdjustment\CBCModal.jsx
```jsx
<UX
                            id="cbcModalTable"
                            col-data-keys="quarter,totalPayroll,taxablePayroll,benefits"
                            col-header-keys="Quarter,Total,Taxable,Benefit"
                            datacollection="cbcModalViewModel"
                            emptymsg-key="Empty_message"
                            hover="false"
                            keyfield="$id"
                            type="dataTable"
                            customSortFunctions={{
                                Total: customSort,
                                Taxable: customSort,
                                Benefit: customSort
                            }}
                            customContent={{
                                Total: formatTotal,
                                Taxable: formatTaxable,
                                Benefit: formatBenefit,
                            }}
                            ariaLabelText="Breakdown of Payroll and Benefit Charges for selected period"
                            striped={true}
                            responsive={true}
                            bordered="true"
                            class="table"
                        />
```

---

## ADA COMPLIANT PATTERN (dataTable) from app\src\Pages\Revenue\AccountMaintenance\CalculateOrAdjustIndividualRate\ManualRateDataAdjustment\ReserveBalanceModal.jsx
```jsx
<UX
                            id="abcTable"
                            col-data-keys="paymentNumber,paymentReceived,amount"
                            col-header-keys="paymentNU,recvdDt,pmtamount"
                            datacollection="reserverBalanacePaymentViewModel"
                            emptymsg-key="Empty_message"
                            hover="false"
                            keyfield="$id"
                            type="dataTable"
                            customSortFunctions={{
                                paymentNU: customSort,
                                recvdDt: customSort,
                                amount: customSort
                            }}
                            className='text-nowrap'
                            customContent={{
                                recvdDt: formatRecvdDt,
                                abcAmt: formatAmount
                            }}
                            striped={true}
                            responsive={true}
                            bordered="true"
                            ariaLabelText="Payment breakdown for computation period"
                            class="table"
                        />
```