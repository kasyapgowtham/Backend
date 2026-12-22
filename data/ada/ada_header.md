# ADA examples for Lift <UX type="header">

---

## ADA FIX (header) from app/src/Pages/DUA/IdentifyAffectedEmployment/#index.root.jsx
BEFORE:
```jsx
                                        <UX type="para" labelKey="requiredinstructionaltext"></UX>
                                    </UX>
                                </UX>

                            </UX>
                        </UX>
                        <UX type="row">
                            <UX
                                type="para"
                                labelKey="verifyworkstatuspara"
                                id="independentcontractor"></UX>
                            <UX
                                linkWith="independentcontractor"
                                position="top"
                                type="tooltip"
                                tooltipIcon="fa fa-info-circle"
                                ariaLabel={Util.getLabelValue('verifyworkstatuspara') + ' ' + Util.getLabelValue('tooltip') + ' ' + Util.getLabelValue('independentcontractortooltip')}
                                labelKey="independentcontractortooltip"></UX>
                        </UX>
                        <UX type="row">
                            <UX type="column" className="pl-0">
                                <UX type="header" size="2" labelKey="affectedemploymentheader" className="section-header-h2"></UX>
                            </UX>
                        </UX>
                        <UX
```
AFTER (ADA compliant):
```jsx
                                        <UX type="para" labelKey="requiredinstructionaltext"></UX>
                                    </UX>
                                </UX>

                            </UX>
                        </UX>
                        <UX type="row">
                            <UX type="column" className="pl-0">
                                <UX type="header" size="2" labelKey="affectedemploymentheader" className="section-header-h2"></UX>
                            </UX>
                        </UX>
                        <UX
```

---

## ADA FIX (header) from app/src/Pages/ViewAndMaintain/ChildSupportSummary/#index.root.jsx
BEFORE:
```jsx
                            <UX type="header" labelKey="addchildsupportheader" header-size="2"></UX>
                        </UX>
                        <UX type="lineBreak"></UX>
                    </UX>

                    <UX type="row" className="row col-sm-12">
                        <UX type="column" className="col-sm-5 pl-3 flexinline">
                            <UX type="para" labelKey="selectstateorterritorytext"></UX>
                            <span className="required-asterisk" aria-hidden="true"></span>
                        </UX>
                        <UX type="column" className="col-sm-7 pl-3 text-right">
                            <UX
                                type="select"
                                model="childSupportViewModel.selectedState_CD"
                                ref-table="STATE_PRVNC"
```
AFTER (ADA compliant):
```jsx
                            <UX type="header" labelKey="addchildsupportheader" header-size="2"></UX>
                        </UX>
                        <UX type="lineBreak"></UX>
                    </UX>

                    <UX type="row" className="row col-sm-12">
                        <UX type="column" className="col-sm-5 pl-3">
                            <UX type="para" labelKey="selectstateorterritorytext" className="required-asterisk"></UX>
                        </UX>
                        <UX type="column" className="col-sm-7 pl-3 text-right">
                            <UX
                                type="select"
                                model="childSupportViewModel.selectedState_CD"
                                ref-table="STATE_PRVNC"
```

---

## ADA FIX (header) from app/src/Pages/ClaimantCertification/RequestWeeklyBenefit/#index.root.jsx
BEFORE:
```jsx
                        <UX type="column" className="mb-0 pb-0">

                            <UX type="para" labelKey="pleasenotelbl" className="mb-0 pb-0 bold-text"></UX>
                        </UX>
                        <div className="col-12 mb-0 pb-0">

                            <ul role="list" className="list-unstyled mb-0 pb-0">
                                <li className="mb-2">
                                    <UX type="para" labelKey="para4lbl" className="mb-0 pb-0"></UX>
                                </li>


                                <li className="mb-2">
                                    <UX type="para" labelKey="para5lbl" className="mb-0 pb-0"></UX>
                                </li>

                                <li className="mb-2">
                                    <UX type="para" labelKey="para6lbl" className="mb-0 pb-0"></UX>
                                </li>                                
                            </ul>
                        </div>
                        <UX type="column" className="mb-0 pb-0">
                            <UX
                                type="header"
                                header-size="2"
```
AFTER (ADA compliant):
```jsx
                        <UX type="column" className="mb-0 pb-0">

                            <UX type="para" labelKey="pleasenotelbl" className="mb-0 pb-0 bold-text"></UX>
                        </UX>
                        <div className="col-12 mb-0 pb-0">

                            <ul className="list-unstyled mb-0 pb-0">
                                <li className="mb-2">
                                    <UX type="para" labelKey="para4lbl" className="mb-0 pb-0"></UX>
                                </li>

                                <li className="mb-2">
                                    <UX type="para" labelKey="para5lbl" className="mb-0 pb-0"></UX>
                                </li>

                                <li className="mb-2">
                                    <UX type="para" labelKey="para6lbl" className="mb-0 pb-0"></UX>
                                </li>
                            </ul>
                        </div>
                        <UX type="column" className="mb-0 pb-0">
                            <UX
                                type="header"
                                header-size="2"
```

---

## ADA FIX (header) from app/src/Pages/Revenue/AccountMaintenance/TreasuryTaxRegistration/#Index.root.jsx
BEFORE:
```jsx
                                disabled={AppContext.model.getValue('isDisable3')}
                            />
                            <UX
                                selector="#estwithholdingtaxtooltip"
                                position="top"
                                type="tooltip"
                                ariaLabel={ Util.getLabelValue('adaestwithholdingtaxtooltip')}
                                tooltipIcon="fa fa-info-circle">
                                <UX type="section" labelKey="estwithholdingtaxtooltip"></UX>
                            </UX>
                        </UX>
                        <UX type="row" className="d-inline">
                            <UX type="header" header-size="2" labelKey="annualgrossreceipts"></UX>
```
AFTER (ADA compliant):
```jsx
                                disabled={AppContext.model.getValue('isDisable3')}
                            />
                            <UX
                                selector="#estwithholdingtaxtooltip"
                                position="top"
                                type="tooltip"
                                ariaLabel={Util.getLabelValue('adaestwithholdingtaxtooltip')}
                                tooltipIcon="fa fa-info-circle">
                                <UX type="section" labelKey="estwithholdingtaxtooltip"></UX>
                            </UX>
                        </UX>
                        <UX type="row" className="d-inline">
                            <UX type="header" header-size="2" labelKey="annualgrossreceipts"></UX>
```

---

## ADA FIX (header) from app/src/Pages/Bam/GenerateCorespondence/Index.jsx
BEFORE:
```jsx
                                submit(true, data);
                            }}></CustomFormIo>
                    </UX>
                </UX>
                <UX type="row" className="col-sm-12 ux-row-center">
                    <UX type="modal" isOpen={AppContext.model.getValue('Generatecorres.Employers')}
                        requestClose={closeEmployerModal}>
                        <UX type="row" className="border-bottom bam-dialog-header modal-close">
                            <UX type="column" className="bam-dialog-title">
                                <UX type="header" header-size="2" labelKey="employerlbl"></UX>
                            </UX>
                            <UX
                                type="button"
                                readOnly={false}
                                preIconClass="far fa-2x fa-times-circle"
                                className="justify-content-center pr-3 bam-dialog-close"
```
AFTER (ADA compliant):
```jsx
                                submit(true, data);
                            }}></CustomFormIo>
                    </UX>
                </UX>
                <UX type="row" className="col-sm-12 ux-row-center">
                    <UX type="modal" isOpen={AppContext.model.getValue('Generatecorres.Employers')}
                        requestClose={closeEmployerModal}
                        ariaLabelledBy="bam-employer-dialog-title">
                        <UX type="row" className="border-bottom bam-dialog-header modal-close">
                            <UX type="column" className="bam-dialog-title">
                                <UX
                                    id="bam-employer-dialog-title"
                                    type="header"
                                    header-size="1"
                                    labelKey="employerlbl"
                                ></UX>
                            </UX>
                            <UX
                                type="button"
                                readOnly={false}
                                preIconClass="far fa-2x fa-times-circle"
                                className="justify-content-center pr-3 bam-dialog-close"
```

---

## ADA FIX (header) from app/src/Pages/IB6PaperBillDataEntry/#index.root.jsx
BEFORE:
```jsx
                </UX>
                <UX
                    type="modal"
                    isOpen={AppContext.model.getValue('showDeleteConfirmation')}
                    requestClose={cancelDeleteIB6DataEntry}
                    ariaLabelledBy="ib6-delete-confirmation-title"
                >
                    <UX type="section" className="p-3">
                        <UX
                            id="ib6-delete-confirmation-title"
                            type="header"
                            header-size="2"
                            labelKey="confirm"
                        />
                        <UX
                            id="ib6-delete-confirmation-message"
                            type="para"
                            aria-live="assertive"
                            aria-atomic="true"
                        >
                            {Util.getLabelValue('ib6DeleteConfirmationMessage')}
                        </UX>
                        <UX groupAlign="center" type="buttonGroup">
                            <UX
                                id="confirm-delete"
```
AFTER (ADA compliant):
```jsx
                </UX>
                <UX
                    type="modal"
                    isOpen={AppContext.model.getValue('showDeleteConfirmation')}
                    requestClose={cancelDeleteIB6DataEntry}
                    ariaLabelledBy="ib6-delete-confirmation-title"
                    ariaDescribedby="ib6-delete-confirmation-message"
                    onAfterOpen={handleDeleteConfirmationAfterOpen}
                    onAfterClose={focusDeleteButton}
                    shouldReturnFocusAfterClose={false}
                >
                    <UX type="section" className="p-3">
                        <UX
                            id="ib6-delete-confirmation-title"
                            type="header"
                            header-size="1"
                            labelKey="confirm"
                        />
                        <UX
                            id="ib6-delete-confirmation-message"
                            type="para"
                        >
                            {Util.getLabelValue('ib6DeleteConfirmationMessage')}
                        </UX>
                        <UX groupAlign="center" type="buttonGroup">
                            <UX
                                id="confirm-delete"
```

---

## ADA FIX (header) from app/src/Pages/ProtestMonetary/MonetaryProtestRequest/#index.root.jsx
BEFORE:
```jsx
                    <UX type="row" className="mt-2">
                        <UX type="header" header-size="2" labelKey="uploadedfilestable"></UX>
                    </UX>
                    <span aria-hidden="true">
                        <UX type="header" header-size="2" labelKey="uploadedfilestable" className="sr-only"></UX>
                    </span>
                    <UX type="row" className="data-table-styled">
                        <UX
                            col-data-keys="fileName"
                            col-header-keys="filenamekey,action"
                            datacollection="businessDocuments"
                            emptymsg-key="Empty_message"
```
AFTER (ADA compliant):
```jsx
                    <UX type="row" className="mt-2">
                        <UX type="header" header-size="2" labelKey="uploadedfilestable"></UX>
                    </UX>
                    <span aria-hidden="true">
                        <UX type="header" header-size="2" labelKey="uploadedfilestable" className="sr-only"></UX>
                    </span>
                    <span
                        ref={deleteLiveRegionRef}
                        role="alert"
                        aria-atomic="true"
                        className="sr-only"
                    />
                    <span ref={deleteFocusTrapRef} tabIndex="-1" className="sr-only" />
                    <UX type="row" className="data-table-styled">
                        <UX
                            col-data-keys="fileName"
                            col-header-keys="filenamekey,action"
                            datacollection="businessDocuments"
                            emptymsg-key="Empty_message"
```

---

## ADA FIX (header) from app/src/Pages/AppealReqInfo/#index.root.jsx
BEFORE:
```jsx
            ref-table-list="ADDITIONAL_PREFERRED_LANGUAGES_FOR_APPEAL,PREFERRED_LANGUAGES,ADDITIONAL_PREFERRED_LANGUAGES">
            <UX type="card">
                <UX type="customspinner"></UX>
                <p className="sr-only" id="openstabid" aria-hidden="true" tabIndex="-1">
                    {Util.getLabelValue('openstab')}
                </p>
                <UX type="row" className="ux-row-center">
                    <UX type="column" className="ux-col-12">
                        <UX type="row" className="ux-row-center" showIf={AppContext.model.getValue('entityTypeCD') !== 'AGEN'}>
                            <UX type="column" className="ux-col-12">
                                <UX type="row" className="d-inline-block w-100 subtitle2Border mb-2">
                                    <UX type="header" header-size="1" labelKey="contactinfo" className=""></UX>
```
AFTER (ADA compliant):
```jsx
            ref-table-list="ADDITIONAL_PREFERRED_LANGUAGES_FOR_APPEAL,PREFERRED_LANGUAGES,ADDITIONAL_PREFERRED_LANGUAGES">
            <UX type="card">
                <UX type="customspinner"></UX>
                <p className="sr-only" id="openstabid" aria-hidden="true" tabIndex="-1">
                    {Util.getLabelValue('openstab')}
                </p>
                <span className="sr-only" role="alert" aria-live="assertive" aria-atomic="true">
                    {fileStatusMessage}
                </span>
                <UX type="row" className="ux-row-center">
                    <UX type="column" className="ux-col-12">
                        <UX type="row" className="ux-row-center" showIf={AppContext.model.getValue('entityTypeCD') !== 'AGEN'}>
                            <UX type="column" className="ux-col-12">
                                <UX type="row" className="d-inline-block w-100 subtitle2Border mb-2">
                                    <UX type="header" header-size="1" labelKey="contactinfo" className=""></UX>
```

---

## ADA FIX (header) from app/src/Pages/RTAAContinuedClaim/TAATrainingCertification/#index.root.jsx
BEFORE:
```jsx
            <UX
                id={`deleteFileButton_${row.rowId}`}
                type="button"
                useAriaTag="true"
                symbol="far fa-trash-alt"
                className="individualForm icon-primary cursor-pointer deletebutton"
                click={() => {
                    deleteFile(index);
                }}
                arialabel={`${Util.getLabelValue('delete')} ${row.fileName}`}
            />
        );
    };
    return (
        <UX type="section" sectionType="div">
            <UX type="customspinner" loading={AppContext.model.getValue('showSpinner')}></UX>
            <UX type="card" body-class="align-items-stretch">
                <UX type="row" className="col-xl-12 justify-content-center">
                    <UX type="column" className="pl-0 ux-col-xs12">
                        <UX type="header" size="1" className="ml-4" labelKey="traincert"></UX>
                        <UX type="row" className="ml-4">
                            <UX type="column">
```
AFTER (ADA compliant):
```jsx
            <UX
                id={`deleteFileButton_${row.rowId}`}
                type="button"
                useAriaTag="true"
                symbol="far fa-trash-alt"
                className="individualForm icon-primary cursor-pointer deletebutton"
                click={(e) => deleteFile(row.rowId, e)}
                arialabel={`${Util.getLabelValue('delete')} ${row.fileName}`}
            />
        );
    };
    return (
        <UX type="section" sectionType="div">
            <UX type="customspinner" loading={AppContext.model.getValue('showSpinner')}></UX>
            <UX
                type="section"
                sectionType="div"
                className="sr-only"
                role="status"
                aria-live="assertive"
                aria-atomic="true"
            >
                {AppContext.model.getValue('taaTraining.srStatusMessage')}
            </UX>
            <UX type="card" body-class="align-items-stretch">
                <UX type="row" className="col-xl-12 justify-content-center">
                    <UX type="column" className="pl-0 ux-col-xs12">
                        <UX type="header" size="1" className="ml-4" labelKey="traincert"></UX>
                        <UX type="row" className="ml-4">
                            <UX type="column">
```

---

## ADA FIX (header) from app/src/Pages/DUA/InitialQuestions/#index.root.jsx
BEFORE:
```jsx
                                    return <UX type="para" className="mt-2" labelKey="countyNotMatch"></UX>;
                                }
                                return regionCounties.map((regionGroup) => {
                                    const filtered = getFilteredCounties(regionGroup.counties);
                                    if (filtered.length === 0) return null;
                                    return (
                                        <div id={`region-card-${regionGroup.region}`} aria-label={regionGroup.region + " group of " + filtered.length}>
                                            <UX type="card" key={regionGroup.region} className="mb-3">
                                                <UX type="header" size="3" className="font-weight-bold w-100 mb-2">
                                                    {regionGroup.region}
                                                </UX>
                                                <UX
                                                    model="questionsViewModel.countyCD"
```
AFTER (ADA compliant):
```jsx
                                    return <UX type="para" className="mt-2" labelKey="countyNotMatch"></UX>;
                                }
                                return regionCounties.map((regionGroup) => {
                                    const filtered = getFilteredCounties(regionGroup.counties);
                                    if (filtered.length === 0) return null;
                                    return (
                                        <div id={`region-card-${regionGroup.region}`}>
                                            <UX type="card" key={regionGroup.region} className="mb-3">
                                                <UX type="header" size="3" className="font-weight-bold w-100 mb-2">
                                                    {regionGroup.region}
                                                </UX>
                                                <UX
                                                    model="questionsViewModel.countyCD"
```

---

## ADA FIX (header) from app/src/Pages/ClaimantLogin/Identification/#index.root.jsx
BEFORE:
```jsx
    };


    return (
        <UX type="page" readOnlyMode={SecureComponent()} ref-table-list="CLAIMANT_WAGE_RANGE,YESNO">
            <UX type="customspinner" loading={showSpinner}></UX>
            <UX type="section" sectionType="main" id="content" tabIndex="-1">
                <UX type="card" showIf={!AppContext.model.getValue('ssnpass')}>
                    <UX type="row" className="col-xl-12 col-md-12 col-sm-12">
                        <UX type="column">
                            <UX type="row">
                                <UX type="column" className=" pl-0">
                                    <UX type="header" labelKey="ssnidentificationlbl"></UX>
```
AFTER (ADA compliant):
```jsx
    };


    return (
        <UX type="page" readOnlyMode={SecureComponent()} ref-table-list="CLAIMANT_WAGE_RANGE,YESNO">
            <UX type="customspinner" loading={showSpinner}></UX>
            <UX type="section" sectionType="div" id="claimant-identification-content">
                <UX type="card" showIf={!AppContext.model.getValue('ssnpass')}>
                    <UX type="row" className="col-xl-12 col-md-12 col-sm-12">
                        <UX type="column">
                            <UX type="row">
                                <UX type="column" className=" pl-0">
                                    <UX type="header" labelKey="ssnidentificationlbl"></UX>
```

---

## ADA FIX (header) from app/src/Pages/ClaimantHome/#Index.root.jsx
BEFORE:
```jsx
                    <UX type="row" className="mt-3 pl-2">
                        <UX
                            type="header"
                            id="weekCert"
                            size="2"
                            labelKey="weeklycertificationslbl"></UX>
                        <UX
                            linkWith="weekCert"
                            position="top"
                            ariaLabel={Util.getLabelValue('weeklycertificationslbl') + Util.getLabelValue('tooltip') + Util.getLabelValue('weeklycertificationtooltiplbl')}
                            type="tooltip"
                            tooltipIcon="fa fa-info-circle remove-background-color"
                            labelKey="weeklycertificationtooltiplbl"></UX>
                    </UX>
                    <UX type="row" className="pl-2">
                        <UX type="column" className="col-xl-12 col-lg-12 col-md-12 col-12 pl-0">
                            <UX id="tabbed_section_1" type="tabbedSection">
                                <UX tabTitleKey="all" type="tabPanel">
                                    <UX
                                        id="claimanthome-weeklycertificationdatatable-tabb"
```
AFTER (ADA compliant):
```jsx
                    <UX type="row" className="mt-3 pl-2">
                        <UX
                            type="header"
                            id="weekCert"
                            size="2"
                            labelKey="weeklycertificationslbl"></UX>
                    </UX>
                    <UX type="row" className="col-md-8  mt-6">
                            <UX
                            type="para"
                            labelKey="weeklycertificationtooltiplbl"></UX>
                        </UX>
                    <UX type="row" className="pl-2">
                        <UX type="column" className="col-xl-12 col-lg-12 col-md-12 col-12 pl-0">
                            <UX id="tabbed_section_1" type="tabbedSection">
                                <UX tabTitleKey="all" type="tabPanel">
                                    <UX
                                        id="claimanthome-weeklycertificationdatatable-tabb"
```

---

## ADA FIX (header) from app/src/Pages/RTAA/EligibilityBenefitInformation/Index.jsx
BEFORE:
```jsx
    };
    return (
        <UX
            type="modal"
            className="ux-col-lg-6"
            isOpen={AppContext.model.getValue('showEligibilityBenefitInformationModal')}
            requestClose={() => { AppContext.model.setValue('showEligibilityBenefitInformationModal', false) }}
            onAfterOpen={() => setTimeout(applyNewTabLinkAriaLabels, 0)}
        >
            <UX type="page" readOnlyMode={SecureComponent()}>
                <UX type="section">
                    <UX type="row" className="border-bottom">
                        <UX type="column">
                            <UX type="row">
                                <UX type="header" size="1" labelKey="elgbltybnft">
                                    {' '}
                                </UX>
                                <UX type="row" className="col-12">
                                    <UX type="column" className="instrution-alignment">
                                        <UX type="para" labelKey="requiredinstructionaltext"></UX>
                                    </UX>
```
AFTER (ADA compliant):
```jsx
    };
    return (
        <UX
            type="modal"
            className="ux-col-lg-6"
            isOpen={AppContext.model.getValue('showEligibilityBenefitInformationModal')}
            ariaLabelledby="eligibilityBenefitDialogTitle"
            requestClose={closeEligibilityBenefitInformationModal}
            onAfterOpen={handleAfterOpen}
        >
            <UX type="page" readOnlyMode={SecureComponent()}>
                <UX type="section" id="eligibilityBenefitDialog" tabIndex="-1">
                    <UX type="row" className="border-bottom">
                        <UX type="column">
                            <UX type="row">
                                <UX type="header" id="eligibilityBenefitDialogTitle" size="1" labelKey="elgbltybnft">
                                    {' '}
                                </UX>
                                <UX type="row" className="col-12">
                                    <UX type="column" className="instrution-alignment">
                                        <UX type="para" labelKey="requiredinstructionaltext"></UX>
                                    </UX>
```

---

## ADA FIX (header) from app/src/Pages/ClaimantLogin/Identification/#index.root.jsx
BEFORE:
```jsx
    };


    return (
        <UX type="page" readOnlyMode={SecureComponent()} ref-table-list="CLAIMANT_WAGE_RANGE,YESNO">
            <UX type="customspinner" loading={showSpinner}></UX>
            <UX type="section" sectionType="div" id="content" tabIndex="-1">
                <UX type="card" showIf={!AppContext.model.getValue('ssnpass')}>
                    <UX type="row" className="col-xl-12 col-md-12 col-sm-12">
                        <UX type="column">
                            <UX type="row">
                                <UX type="column" className=" pl-0">
                                    <UX type="header" labelKey="ssnidentificationlbl"></UX>
```
AFTER (ADA compliant):
```jsx
    };


    return (
        <UX type="page" readOnlyMode={SecureComponent()} ref-table-list="CLAIMANT_WAGE_RANGE,YESNO">
            <UX type="customspinner" loading={showSpinner}></UX>
            <UX type="section" sectionType="main" id="content" tabIndex="-1">
                <UX type="card" showIf={!AppContext.model.getValue('ssnpass')}>
                    <UX type="row" className="col-xl-12 col-md-12 col-sm-12">
                        <UX type="column">
                            <UX type="row">
                                <UX type="column" className=" pl-0">
                                    <UX type="header" labelKey="ssnidentificationlbl"></UX>
```

---

## ADA FIX (header) from app/src/Pages/ClaimantLogin/Identification/#index.root.jsx
BEFORE:
```jsx
    };


    return (
        <UX type="page" readOnlyMode={SecureComponent()} ref-table-list="CLAIMANT_WAGE_RANGE,YESNO">
            <UX type="customspinner" loading={showSpinner}></UX>
            <UX type="section" sectionType="div" id="main-content" tabIndex="-1">
                <UX type="card" showIf={!AppContext.model.getValue('ssnpass')}>
                    <UX type="row" className="col-xl-12 col-md-12 col-sm-12">
                        <UX type="column">
                            <UX type="row">
                                <UX type="column" className=" pl-0">
                                    <UX type="header" labelKey="ssnidentificationlbl"></UX>
```
AFTER (ADA compliant):
```jsx
    };


    return (
        <UX type="page" readOnlyMode={SecureComponent()} ref-table-list="CLAIMANT_WAGE_RANGE,YESNO">
            <UX type="customspinner" loading={showSpinner}></UX>
            <UX type="section" sectionType="div" id="content" tabIndex="-1">
                <UX type="card" showIf={!AppContext.model.getValue('ssnpass')}>
                    <UX type="row" className="col-xl-12 col-md-12 col-sm-12">
                        <UX type="column">
                            <UX type="row">
                                <UX type="column" className=" pl-0">
                                    <UX type="header" labelKey="ssnidentificationlbl"></UX>
```

---

## ADA FIX (header) from app/src/Pages/DUA/InitialQuestions/#index.root.jsx
BEFORE:
```jsx
                                    return <UX type="para" className="mt-2" labelKey="countyNotMatch"></UX>;
                                }
                                return regionCounties.map((regionGroup) => {
                                    const filtered = getFilteredCounties(regionGroup.counties);
                                    if (filtered.length === 0) return null;
                                    return (
                                        <div id={`region-card-${regionGroup.region}`}>
                                            <UX type="card" key={regionGroup.region} className="mb-3">
                                                <UX type="header" size="3" className="font-weight-bold w-100 mb-2">
                                                    {regionGroup.region}
                                                </UX>
                                                <UX
                                                    model="questionsViewModel.countyCD"
```
AFTER (ADA compliant):
```jsx
                                    return <UX type="para" className="mt-2" labelKey="countyNotMatch"></UX>;
                                }
                                return regionCounties.map((regionGroup) => {
                                    const filtered = getFilteredCounties(regionGroup.counties);
                                    if (filtered.length === 0) return null;
                                    return (
                                        <div id={`region-card-${regionGroup.region}`} aria-label={regionGroup.region + " group of " + filtered.length}>
                                            <UX type="card" key={regionGroup.region} className="mb-3">
                                                <UX type="header" size="3" className="font-weight-bold w-100 mb-2">
                                                    {regionGroup.region}
                                                </UX>
                                                <UX
                                                    model="questionsViewModel.countyCD"
```

---

## ADA FIX (header) from app/src/Pages/FieldAudit/#index.root.jsx
BEFORE:
```jsx

                    </UX>
                </UX>
                <UX type="row" className="col-xl-12 col-md-12 col-sm-12 justify-content-center">
                    <UX type="column">
                        <UX type="header" className="dtmb-h2-style" labelKey="instructionsHdr" header-size="2"></UX>
                        <hr></hr>
                    </UX>
                </UX>

                <UX type="row" className="col-xl-12 col-md-12 col-sm-12 justify-content-center">
                    <UX type="column">
                        <UX type="header" className="dtmb-h2-style" labelKey="unemployedWorkerHdr" header-size="2"></UX>
```
AFTER (ADA compliant):
```jsx

                    </UX>
                </UX>
                <UX type="row" className="col-xl-12 col-md-12 col-sm-12 justify-content-center">
                    <UX type="column">
                        <UX type="header" className="dtmb-h2-style" labelKey="instructionsHdr" header-size="2"></UX>
                        <hr aria-hidden="true" role="presentation"></hr>
                    </UX>
                </UX>

                <UX type="row" className="col-xl-12 col-md-12 col-sm-12 justify-content-center">
                    <UX type="column">
                        <UX type="header" className="dtmb-h2-style" labelKey="unemployedWorkerHdr" header-size="2"></UX>
```

---

## ADA FIX (header) from app/src/Pages/RTAA/RTAAInfo/Index.jsx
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

## ADA FIX (header) from app/src/Pages/RTAA/RTAAInfo/Index.jsx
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

## ADA FIX (header) from app/src/Pages/Extensions/EmploymentDetails/OutOfStateEmploymentDetails/#Index.root.jsx
BEFORE:
```jsx
                        showIf={!AppContext.model.getValue('CollectEmprInfo.ShowIssueComponent')}>
                        <UX type="row">
                            <UX type="header" header-size="2" labelKey="StateWhereWorked" className="dtmb-section-heading"></UX>
                        </UX>
                        <UX type="row">
                            <UX type="row" className="pl-0 d-flex pt-0 search-row">
                                <p className="sr-only" id="opensamodalid" aria-hidden="true">
                                    {Util.getLabelValue('opensamodal')}
                                </p>
                                <UX
                                    type="label"
                                    className="pt-1"
                                    required
                                    labelKey="areaofwork"
                                    labelSubstituteText={labelErrors.translate('areaofwork')}
```
AFTER (ADA compliant):
```jsx
                        showIf={!AppContext.model.getValue('CollectEmprInfo.ShowIssueComponent')}>
                        <UX type="row">
                            <UX type="header" header-size="2" labelKey="StateWhereWorked" className="dtmb-section-heading"></UX>
                        </UX>
                        <UX type="row">
                            <UX type="row" className="pl-0 d-flex pt-0 search-row">
                                <UX
                                    type="label"
                                    className="pt-1"
                                    required
                                    labelKey="areaofwork"
                                    labelSubstituteText={labelErrors.translate('areaofwork')}
```

---

## ADA FIX (header) from app/src/Pages/ViewAndMaintain/TRA/GeneralInformationScreen/#index.root.jsx
BEFORE:
```jsx
        .getValue('certifiedEmpViewModels')
        ?.some((item) => item.checkedIn);

    return (
        <UX type="page" readOnlyMode={SecureComponent()}>
            <UX type="customspinner" loading={AppContext.model.getValue('showSpinner')}></UX>
            <UX type="row" className="col-xl-12 justify-content-center">
                <UX type="column" className="pl-0">
                    <UX type="row" className="d-inline-block w-100 subtitle2Border">
                        <UX type="column" className="pl-0">
                            <UX type="header" size="1" labelKey="taaheader"></UX>
                        </UX>
```
AFTER (ADA compliant):
```jsx
        .getValue('certifiedEmpViewModels')
        ?.some((item) => item.checkedIn);

    return (
        <UX type="page" readOnlyMode={SecureComponent()}>
            <UX type="customspinner" loading={AppContext.model.getValue('showSpinner')}></UX>
            <span id="delete-status-msg" className="sr-only" aria-live="assertive" role="alert"></span>
            <UX type="row" className="col-xl-12 justify-content-center">
                <UX type="column" className="pl-0">
                    <UX type="row" className="d-inline-block w-100 subtitle2Border">
                        <UX type="column" className="pl-0">
                            <UX type="header" size="1" labelKey="taaheader"></UX>
                        </UX>
```

---

## ADA FIX (header) from app/src/Pages/Appeal/AppealCaseFolderClaimant/#index.root.jsx
BEFORE:
```jsx
        );
    };
    return (
        <UX type="page" readOnlyMode={SecureComponent()} ref-table-list="Appeal_Source_Codes">
            <UX type="card">
                <UX type="customspinner" loading={AppContext.model.getValue('showSpinner')}></UX>
                <UX type="row" className="ux-row-center">
                    <UX type="column" className="ux-col-12">
                        <UX type="row" className="d-inline-block w-100 subtitle2Border mb-2">
                            <UX type="header" header-size="1" labelKey="appealCaseFolder"></UX>
                        </UX>
                        <UX
```
AFTER (ADA compliant):
```jsx
        );
    };
    return (
        <UX type="page" readOnlyMode={SecureComponent()} ref-table-list="Appeal_Source_Codes">
            <UX type="card">
                <UX type="customspinner" loading={AppContext.model.getValue('showSpinner')}></UX>
                <p className="sr-only" id="openstabid" aria-hidden="true" tabIndex="-1">
                    {appConstants.openstab}
                </p>
                <UX type="row" className="ux-row-center">
                    <UX type="column" className="ux-col-12">
                        <UX type="row" className="d-inline-block w-100 subtitle2Border mb-2">
                            <UX type="header" header-size="1" labelKey="appealCaseFolder"></UX>
                        </UX>
                        <UX
```

---

## ADA FIX (header) from app/src/Pages/Bam/SummaryOfInvestigation/#Index.root.jsx
BEFORE:
```jsx
        AppContext.notification.clearInfo();
    }
    return (
        <UX type="page" readOnlyMode={SecureComponent()} ref-table-list="BAM_SummaryofInvestigation_Source">
            <UX type="customspinner" loading={AppContext.model.getValue('showSpinner')}></UX>

            <UX type="row" className="col-xl-12 col-md-12 col-sm-12">
                <UX type="column">
                    <UX type="row" className="d-inline-block w-100 subtitle2Border">
                        <UX type="header" labelKey="summaryofinvestigationlbl" header-size="1" className="h1class"></UX>
                        <UX type="row">
                            <UX type="column">
```
AFTER (ADA compliant):
```jsx
        AppContext.notification.clearInfo();
    }
    return (
        <UX type="page" readOnlyMode={SecureComponent()} ref-table-list="BAM_SummaryofInvestigation_Source">
            <UX type="customspinner" loading={AppContext.model.getValue('showSpinner')}></UX>

            <div role="status" aria-live="polite" aria-atomic="true" className="sr-only">
                {AppContext.model.getValue('attachStatusMsg') || ''}
            </div>

            <UX type="row" className="col-xl-12 col-md-12 col-sm-12">
                <UX type="column">
                    <UX type="row" className="d-inline-block w-100 subtitle2Border">
                        <UX type="header" labelKey="summaryofinvestigationlbl" header-size="1" className="h1class"></UX>
                        <UX type="row">
                            <UX type="column">
```

---

## ADA FIX (header) from app/src/Pages/IB4Response/#index.root.jsx
BEFORE:
```jsx
                                    id="responseIndicatorsHeading"
                                    type="header"
                                    size="2"
                                    labelKey="lblresponseindicators"
                                />
                            </UX>
                            <div role="group" aria-labelledby="responseIndicatorsHeading" className="checkBoxGroupTextAlign">
                            <UX type="row">
                                <UX
                                    type="column"
                                    className="col-md-6 col-12 pl-1 d-flex align-items-start">
                                    <UX type="section" className="checkBoxTextAlign">
                                        <UX
```
AFTER (ADA compliant):
```jsx
                                    id="responseIndicatorsHeading"
                                    type="header"
                                    size="2"
                                    labelKey="lblresponseindicators"
                                />
                            </UX>
                            <div
                                id="responseIndicatorsGroup"
                                role="group"
                                aria-labelledby="responseIndicatorsHeading"
                                aria-describedby="responseIndicatorsSummary"
                                className="checkBoxGroupTextAlign">
                                <span id="responseIndicatorsSummary" className="sr-only">
                                    {RESPONSE_INDICATORS_GROUP_SUMMARY}
                                </span>
                            <UX type="row">
                                <UX
                                    type="column"
                                    className="col-md-6 col-12 pl-1 d-flex align-items-start">
                                    <UX type="section" className="checkBoxTextAlign">
                                        <UX
```

---

## ADA FIX (header) from app/src/Pages/IB4Response/#index.root.jsx
BEFORE:
```jsx
                        </UX>
                    </UX>
                    <UX type="lineBreak" />
                    <UX type="row" className="col-sm-12">
                        <UX type="column">
                            <UX type="row" className="d-inline">
                                <UX type="header" size="2" labelKey="lblresponseindicators" />
                            </UX>
                            <UX type="row">
                                <UX
                                    type="column"
                                    className="col-md-6 col-12 pl-1 d-flex align-items-start">
                                    <UX type="section" className="checkBoxTextAlign">
                                        <UX
```
AFTER (ADA compliant):
```jsx
                        </UX>
                    </UX>
                    <UX type="lineBreak" />
                    <UX type="row" className="col-sm-12">
                        <UX type="column">
                            <UX type="row" className="d-inline">
                                <UX
                                    id="responseIndicatorsHeading"
                                    type="header"
                                    size="2"
                                    labelKey="lblresponseindicators"
                                />
                            </UX>
                            <div role="group" aria-labelledby="responseIndicatorsHeading" className="checkBoxGroupTextAlign">
                            <UX type="row">
                                <UX
                                    type="column"
                                    className="col-md-6 col-12 pl-1 d-flex align-items-start">
                                    <UX type="section" className="checkBoxTextAlign">
                                        <UX
```

---

## ADA FIX (header) from app/src/Pages/ClaimantLogin/Identification/#index.root.jsx
BEFORE:
```jsx
    };


    return (
        <UX type="page" readOnlyMode={SecureComponent()} ref-table-list="CLAIMANT_WAGE_RANGE,YESNO">
            <UX type="customspinner" loading={showSpinner}></UX>
            <UX type="section" sectionType="div">
                <UX type="card" showIf={!AppContext.model.getValue('ssnpass')}>
                    <UX type="row" className="col-xl-12 col-md-12 col-sm-12">
                        <UX type="column">
                            <UX type="row">
                                <UX type="column" className=" pl-0">
                                    <UX type="header" labelKey="ssnidentificationlbl"></UX>
```
AFTER (ADA compliant):
```jsx
    };


    return (
        <UX type="page" readOnlyMode={SecureComponent()} ref-table-list="CLAIMANT_WAGE_RANGE,YESNO">
            <UX type="customspinner" loading={showSpinner}></UX>
            <UX type="section" sectionType="div" id="main-content" tabIndex="-1">
                <UX type="card" showIf={!AppContext.model.getValue('ssnpass')}>
                    <UX type="row" className="col-xl-12 col-md-12 col-sm-12">
                        <UX type="column">
                            <UX type="row">
                                <UX type="column" className=" pl-0">
                                    <UX type="header" labelKey="ssnidentificationlbl"></UX>
```

---

## ADA FIX (header) from app/src/Pages/RTAA/ContactInformation/#index.root.jsx
BEFORE:
```jsx

                    <UX type="header" labelKey="commnprefhdr" header-size="2"></UX>
                    <UX
                        selector="#differentcontact_label"
                        position="top"
                        type="tooltip"
                        ariaLabel={Util.getLabelValue('commnprefhdr') + Util.getLabelValue('tooltip')}
                        tooltipIcon="fa fa-info-circle"
                        id="differentcontacttext"
                        labelKey="differentcontacttext"
                        linkWith="diffcontact"></UX>
                    <UX type="row" className="mt-n4">
                        <UX
```
AFTER (ADA compliant):
```jsx

                    <UX type="header" labelKey="commnprefhdr" header-size="2"></UX>
                    <UX
                        selector="#differentcontact_label"
                        position="top"
                        type="tooltip"
                        ariaLabel={Util.getLabelValue('commnprefhdr') + ' ' + Util.getLabelValue('tooltip') + ' ' + Util.getLabelValue('differentcontacttext')}
                        tooltipIcon="fa fa-info-circle"
                        id="differentcontacttext"
                        labelKey="differentcontacttext"
                        linkWith="diffcontact"></UX>
                    <UX type="row" className="mt-n4">
                        <UX
```

---

## ADA FIX (header) from app/src/Pages/DUA/IdentifyAffectedEmployment/#index.root.jsx
BEFORE:
```jsx
                                id="independentcontractor"></UX>
                            <UX
                                linkWith="independentcontractor"
                                position="top"
                                type="tooltip"
                                tooltipIcon="fa fa-info-circle"
                                ariaLabel={Util.getLabelValue('verifyworkstatuspara') + ' ' + Util.getLabelValue('tooltip')}
                                labelKey="independentcontractortooltip"></UX>
                        </UX>
                        <UX type="row">
                            <UX type="column" className="pl-0">
                                <UX type="header" size="2" labelKey="affectedemploymentheader" className="section-header-h2"></UX>
                            </UX>
```
AFTER (ADA compliant):
```jsx
                                id="independentcontractor"></UX>
                            <UX
                                linkWith="independentcontractor"
                                position="top"
                                type="tooltip"
                                tooltipIcon="fa fa-info-circle"
                                ariaLabel={Util.getLabelValue('verifyworkstatuspara') + ' ' + Util.getLabelValue('tooltip') + ' ' + Util.getLabelValue('independentcontractortooltip')}
                                labelKey="independentcontractortooltip"></UX>
                        </UX>
                        <UX type="row">
                            <UX type="column" className="pl-0">
                                <UX type="header" size="2" labelKey="affectedemploymentheader" className="section-header-h2"></UX>
                            </UX>
```

---

## ADA FIX (header) from app/src/Pages/Revenue/AccountMaintenance/TreasuryTaxRegistration/#Index.root.jsx
BEFORE:
```jsx
                            />

                            <UX
                                selector="#estsalestaxtooltip"
                                position="top"
                                type="tooltip"
                                tooltipIcon="fa fa-info-circle">
                                <UX type="section" labelKey="estsalestaxtooltip"></UX>
                            </UX>
                        </UX>

                        <UX type="row" className="mt-3">
                            <UX type="header" header-size="2" id="usetax" labelKey="usetax"></UX>
                            <UX
                                selector="#usetaxtooltip"
                                position="top"
                                type="tooltip"
                                tooltipIcon="fa fa-info-circle">
                                <UX type="section" labelKey="usetaxtooltip"></UX>
                            </UX>
                        </UX>

                        <UX type="row">
```
AFTER (ADA compliant):
```jsx
                            />

                            <UX
                                selector="#estsalestaxtooltip"
                                position="top"
                                type="tooltip"
                                ariaLabel={ Util.getLabelValue('adaestsalestaxtooltip')}
                                tooltipIcon="fa fa-info-circle">
                                <UX type="section" labelKey="estsalestaxtooltip"></UX>
                            </UX>
                        </UX>

                        <UX type="row" className="mt-3">
                            <UX type="header" header-size="2" id="usetax" labelKey="usetax"></UX>
                            <UX
                                selector="#usetaxtooltip"
                                position="top"
                                type="tooltip"
                                ariaLabel={Util.getLabelValue('adausetaxtooltip')}
                                tooltipIcon="fa fa-info-circle">
                                <UX type="section" labelKey="usetaxtooltip"></UX>
                            </UX>
                        </UX>

                        <UX type="row">
```

---

## ADA FIX (header) from app/src/Pages/Revenue/AccountMaintenance/TreasuryTaxRegistration/#Index.root.jsx
BEFORE:
```jsx
                                disabled={AppContext.model.getValue('isDisable3')}
                            />
                            <UX
                                selector="#estwithholdingtaxtooltip"
                                position="top"
                                type="tooltip"
                                tooltipIcon="fa fa-info-circle">
                                <UX type="section" labelKey="estwithholdingtaxtooltip"></UX>
                            </UX>
                        </UX>
                        <UX type="row" className="d-inline">
                            <UX type="header" header-size="2" labelKey="annualgrossreceipts"></UX>
```
AFTER (ADA compliant):
```jsx
                                disabled={AppContext.model.getValue('isDisable3')}
                            />
                            <UX
                                selector="#estwithholdingtaxtooltip"
                                position="top"
                                type="tooltip"
                                ariaLabel={ Util.getLabelValue('adaestwithholdingtaxtooltip')}
                                tooltipIcon="fa fa-info-circle">
                                <UX type="section" labelKey="estwithholdingtaxtooltip"></UX>
                            </UX>
                        </UX>
                        <UX type="row" className="d-inline">
                            <UX type="header" header-size="2" labelKey="annualgrossreceipts"></UX>
```

---

## ADA FIX (header) from app/src/Pages/RTAA/ContactInformation/#index.root.jsx
BEFORE:
```jsx

                    <UX type="header" labelKey="commnprefhdr" header-size="2"></UX>
                    <UX
                        selector="#differentcontact_label"
                        position="top"
                        type="tooltip"
                        tooltipIcon="fa fa-info-circle"
                        id="differentcontacttext"
                        labelKey="differentcontacttext"
                        linkWith="diffcontact"></UX>
                    <UX type="row" className="mt-n4">
                        <UX
```
AFTER (ADA compliant):
```jsx

                    <UX type="header" labelKey="commnprefhdr" header-size="2"></UX>
                    <UX
                        selector="#differentcontact_label"
                        position="top"
                        type="tooltip"
                        ariaLabel={Util.getLabelValue('commnprefhdr') + Util.getLabelValue('tooltip')}
                        tooltipIcon="fa fa-info-circle"
                        id="differentcontacttext"
                        labelKey="differentcontacttext"
                        linkWith="diffcontact"></UX>
                    <UX type="row" className="mt-n4">
                        <UX
```

---

## ADA FIX (header) from app/src/Pages/Index.jsx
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

## ADA FIX (header) from app/src/Pages/DUA/IdentifyAffectedEmployment/#index.root.jsx
BEFORE:
```jsx
                                id="independentcontractor"></UX>
                            <UX
                                linkWith="independentcontractor"
                                position="top"
                                type="tooltip"
                                tooltipIcon="fa fa-info-circle"
                                ariaLabel={Util.getLabelValue('verifyworkstatuspara') + ' ' + Util.getLabelValue('tooltip') + ' ' + Util.getLabelValue('independentcontractortooltip')}
                                labelKey="independentcontractortooltip"></UX>
                        </UX>
                        <UX type="row">
                            <UX type="column" className="pl-0">
                                <UX type="header" size="2" labelKey="affectedemploymentheader" className="section-header-h2"></UX>
                            </UX>
```
AFTER (ADA compliant):
```jsx
                                id="independentcontractor"></UX>
                            <UX
                                linkWith="independentcontractor"
                                position="top"
                                type="tooltip"
                                tooltipIcon="fa fa-info-circle"
                                ariaLabel={Util.getLabelValue('verifyworkstatuspara') + ' ' + Util.getLabelValue('tooltip')}
                                labelKey="independentcontractortooltip"></UX>
                        </UX>
                        <UX type="row">
                            <UX type="column" className="pl-0">
                                <UX type="header" size="2" labelKey="affectedemploymentheader" className="section-header-h2"></UX>
                            </UX>
```

---

## ADA FIX (header) from app/src/Pages/AddWorkshareEmployeeFilingMethod/#index.root.jsx
BEFORE:
```jsx
                showIf={AppContext.model.getValue("errorObjList")?.length > 0}
            >
                <UX type="column" className="w-100">
                    <UX type="row">
                        <span
                            style={{ color: 'red', fontWeight: 'bold', marginRight: 3, marginTop: 3 }}
                            aria-label="error" class="fa fa-warning" aria-hidden="true"
                        ></span>
                        <UX
                            id="fieldError"
                            symbol="error"
                            type="fieldError"
                            labelKey="resolveerrorlbl"
                        />
                    </UX>
                    <UX
                        type="header"
```
AFTER (ADA compliant):
```jsx
                showIf={AppContext.model.getValue("errorObjList")?.length > 0}
            >
                <UX type="column" className="w-100">
                    <UX type="row">
                        <span
                            style={{ color: 'red', fontWeight: 'bold', marginRight: 3, marginTop: 3 }}
                            aria-label="error" className="fa fa-warning" aria-hidden="true"
                        ></span>
                        <span className='sr-only'>warning</span>
                        <UX
                            className="ux-error-msg"
                            id="fieldError"
                            symbol="warning"
                            type="fieldError"
                            labelKey="resolveerrorlbl"
                        />
                    </UX>
                    <UX
                        type="header"
```

---

## ADA FIX (header) from app/src/Pages/Index.jsx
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

---

## ADA FIX (header) from app/src/Pages/Benefits/Claims/DUA/IdentifyAffectedEmployment/#index.root.jsx
BEFORE:
```jsx
                                id="independentcontractor"></UX>
                            <UX
                                linkWith="independentcontractor"
                                position="top"
                                type="tooltip"
                                tooltipIcon="fa fa-info-circle"
                                labelKey="independentcontractortooltip"></UX>
                        </UX>
                        <UX type="row">
                            <UX type="column" className="pl-0">
                                <UX type="header" size="2" labelKey="affectedemploymentheader" className="section-header-h2"></UX>
                            </UX>
```
AFTER (ADA compliant):
```jsx
                                id="independentcontractor"></UX>
                            <UX
                                linkWith="independentcontractor"
                                position="top"
                                type="tooltip"
                                tooltipIcon="fa fa-info-circle"
                                ariaLabel = { Util.getLabelValue('verifyworkstatuspara') + ' ' + Util.getLabelValue('tooltip') + ' ' + Util.getLabelValue('independentcontractortooltip')}
                                labelKey="independentcontractortooltip"></UX>
                        </UX>
                        <UX type="row">
                            <UX type="column" className="pl-0">
                                <UX type="header" size="2" labelKey="affectedemploymentheader" className="section-header-h2"></UX>
                            </UX>
```

---

## ADA FIX (header) from app/src/Pages/Benefits/Claims/DUA/AnnualIncomeTaxForm/#index.root.jsx
BEFORE:
```jsx
        setShowDataPrivacyAuth(false);
    };

    return (
        <UX type="page" readOnlyMode={SecureComponent()} ref-table-list="DUA_TAX_FORM">
            <UX type="card">
                <UX type="customspinner" loading={AppContext.model.getValue('showSpinner')}></UX>
                <UX type="row" className="col-xl-12 justify-content-center">
                    <UX type="column">
                        <UX type="row">
                            <UX type="column">
                                <UX type="header" size="1" labelKey="duaannualincomeheader"></UX>
```
AFTER (ADA compliant):
```jsx
        setShowDataPrivacyAuth(false);
    };

    return (
        <UX type="page" readOnlyMode={SecureComponent()} ref-table-list="DUA_TAX_FORM">
            <UX type="card">
                <p className="sr-only" id="openstabid" aria-hidden="true">
                    {Util.getLabelValue('openstab')}
                </p>
                <UX type="customspinner" loading={AppContext.model.getValue('showSpinner')}></UX>
                <UX type="row" className="col-xl-12 justify-content-center">
                    <UX type="column">
                        <UX type="row">
                            <UX type="column">
                                <UX type="header" size="1" labelKey="duaannualincomeheader"></UX>
```

---

## ADA FIX (header) from app/src/Pages/Benefits/Workshare/AddWorkshareEmployeeFilingMethod/#index.root.jsx
BEFORE:
```jsx
                </UX>
            </UX>
            <UX type="row" className="mt-3"
                showIf={AppContext.model.getValue("errorObjList")?.length > 0}
            >
                <UX type="column" className="w-100">
                    <UX type="label" labelKey="resolveerrorlbl" className="m-0 p-0"></UX>
                    <UX
                        type="header"
                        header-size="2"
                        labelKey="filerrorslbl"></UX>
                    <UX
                        col-data-keys="recordNo,data,errorMsg"
```
AFTER (ADA compliant):
```jsx
                </UX>
            </UX>
            <UX type="row" className="mt-3"
                showIf={AppContext.model.getValue("errorObjList")?.length > 0}
            >
                <UX type="column" className="w-100">
                    <UX type="row">
                        <span
                            style={{ color: 'red', fontWeight: 'bold', marginRight: 3, marginTop: 3 }}
                            aria-label="error" class="fa fa-warning" aria-hidden="true"
                        ></span>
                        <UX
                            id="fieldError"
                            symbol="error"
                            type="fieldError"
                            labelKey="resolveerrorlbl"
                        />
                    </UX>
                    <UX
                        type="header"
                        header-size="2"
                        labelKey="filerrorslbl"></UX>
                    <UX
                        col-data-keys="recordNo,data,errorMsg"
```

---

## ADA FIX (header) from app/src/Pages/Benefits/Workshare/ModifyWorksharePlan/#index.root.jsx
BEFORE:
```jsx
        <UX type="page" readOnlyMode={SecureComponent()}>
            <UX
                type="card"
                body-class="align-items-stretch dtmb-page-layout"
                ref-table-list="lookupWTDNReasonCD,lookupTERMReasonCD">
                <UX type="customspinner" loading={AppContext.model.getValue('showSpinner')}></UX>

                {/* Work Share Plan Application  */}
                <>
                    <UX type="row" className="d-inline-block w-100 subtitle2Border">
                        <UX type="column" className="pb-0">
                            <UX type="header" size="1" labelKey="wrkshareplanmodllbl" className="pb-0 h1class"></UX>
                            <UX type="row">
```
AFTER (ADA compliant):
```jsx
        <UX type="page" readOnlyMode={SecureComponent()}>
            <UX
                type="card"
                body-class="align-items-stretch dtmb-page-layout"
                ref-table-list="lookupWTDNReasonCD,lookupTERMReasonCD">
                <UX type="customspinner" loading={AppContext.model.getValue('showSpinner')}></UX>
                <div
                    role="status"
                    aria-live="polite"
                    aria-atomic="true"
                    className="sr-only"
                    style={{ position: 'absolute', left: '-10000px', width: '1px', height: '1px', overflow: 'hidden' }}>
                    {AppContext.model.getValue('ariaLiveAnnouncement')}
                </div>
                {/* Work Share Plan Application  */}
                <>
                    <UX type="row" className="d-inline-block w-100 subtitle2Border">
                        <UX type="column" className="pb-0">
                            <UX type="header" size="1" labelKey="wrkshareplanmodllbl" className="pb-0 h1class"></UX>
                            <UX type="row">
```

---

## ADA FIX (header) from app/src/Pages/Benefits/Claims/TRAContinuedClaim/TRAInitialQuesAbleandAvailWaive/#index.root.jsx
BEFORE:
```jsx
                <UX type="column">
                    <UX type="row">
                        <UX
                            type="para"
                            size="1"
                            labelKey="Initialquestlbl"
                            className="dtmb-instructional-text"></UX>
                    </UX>
                    <hr aria-hidden="true" />
                    <UX type="row">
                        <UX type="column" className="pl-0">
                            <UX type="header" size="1" className="dtmb-h1-heading" labelKey="ableavailablequestionheader"></UX>
                            <UX type="row" className="col-12">
                                <UX type="column">
                                    <UX type="para" labelKey="requiredinstructionaltext"></UX>
                                </UX>
                            </UX>

                        </UX>
                    </UX>
                    <UX type="row">
                        <UX
                            type="radioGroup"
                            model="intialQuestionViewModel.ableIn"
                            required
                            labelKey="questiontwo"
                            vertical-align="false"
```
AFTER (ADA compliant):
```jsx
                <UX type="column">
                    <UX type="row">
                        <UX
                            type="para"
                            size="1"
                            labelKey="Initialquestlbl"
                            className="pageSmallHeaderBlue"></UX>
                    </UX>
                    <hr className="ux-horizontal mt-1 mb-1" aria-hidden="true"></hr>
                    <UX type="header" size="1" labelKey="ableavailablequestionheader"></UX>
                    <UX type="para" labelKey="requiredinstructionaltext"></UX>
                    <UX type="row" className="mt-n3">
                        <UX
                            type="radioGroup"
                            model="intialQuestionViewModel.ableIn"
                            required
                            labelKey="questiontwo"
                            vertical-align="false"
```

---

## ADA COMPLIANT PATTERN (header) from app\src\Pages\UCXandUCFETransactionSearch\#index.root.jsx
```jsx
<UX
                                    type="header"
                                    header-size="1"
                                    labelKey="ucxucfetransctionlbl"
                                    aria-label={Util.getLabelValue('ariaTransactionSearch')} >
```

---

## ADA COMPLIANT PATTERN (header) from app\src\Pages\RTAAContinuedClaim\RTAAContinuedClaimsConfirmation\#index.root.jsx
```jsx
<UX
                                    type="header"
                                    size="1"
                                    labelKey="confirmationmsgarialbl"
                                    aria-label="confirmationmsgarialbl"
                                    className="mb-0 h1class">
```

---

## ADA COMPLIANT PATTERN (header) from app\src\Pages\Appeal\DismissAppeal\#index.root.jsx
```jsx
<UX type="header" id="header2Modal" labelKey="head2" className="sr-only" aria-hidden="true">
```