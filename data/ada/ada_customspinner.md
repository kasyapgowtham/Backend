# ADA examples for Lift <UX type="customspinner">

---

## ADA FIX (customspinner) from app/src/Pages/UCFE/#index.root.jsx
BEFORE:
```jsx
            } catch {
            } finally {
                AppContext.model.setValue('showSpinner', false);
            }
        }
    };

    return (
        <UX type="page" readOnlyMode={SecureComponent()}>
            <span
                id="ucfeErrorAnnouncement"
                role="alert"
                aria-live="assertive"
                aria-atomic="true"
                className="sr-only"
            ></span>
            <UX type="customspinner" loading={AppContext.model.getValue('showSpinner')} />
            <UX type="card">
                <UX type="row" className="pb-3">
                    <GenericWorkflowButtons sourcePage="/UCFE"></GenericWorkflowButtons>
                </UX>
            </UX>
```
AFTER (ADA compliant):
```jsx
            } catch {
            } finally {
                AppContext.model.setValue('showSpinner', false);
            }
        }
    };
    return (
        <UX type="page" readOnlyMode={SecureComponent()}>
            <UX type="customspinner" loading={AppContext.model.getValue('showSpinner')} />
            <UX type="card">
                <UX type="row" className="pb-3">
                    <GenericWorkflowButtons sourcePage="/UCFE"></GenericWorkflowButtons>
                </UX>
            </UX>
```

---

## ADA FIX (customspinner) from app/src/Pages/Advocacy/AdvocacyInvoice/Index.jsx
BEFORE:
```jsx

    return (
        <UX type="page" readOnlyMode={SecureComponent()} ref-table-list="SERVICE_TYPES,YESNO,INVOICE_ACTION,COUNTRY,STATE_PRVNC,INVOICE_FEES">
            <UX type="card">
                <UX type="customspinner" loading={AppContext.model.getValue('showSpinner')}></UX>
                <UX type="para" id="opensmodal" className="sr-only">{appConstant.opensamodal}</UX>
                <UX type="row" className="pb-3" showIf={isNUllOrUndefined(AppContext.model.getValue('rowData.processInstanceId'))}>
                    <GenericWorkflowButtons sourcePage="/Advocacy/AdvocacyInvoice"></GenericWorkflowButtons>
                </UX>
                <UX type="row" className="ux-row-center">
                    <UX type="column" className="ux-col-12">
                        <UX type="row" className="d-inline-block w-100 subtitle2Border">
```
AFTER (ADA compliant):
```jsx

    return (
        <UX type="page" readOnlyMode={SecureComponent()} ref-table-list="SERVICE_TYPES,YESNO,INVOICE_ACTION,COUNTRY,STATE_PRVNC,INVOICE_FEES">
            <UX type="card">
                <UX type="customspinner" loading={AppContext.model.getValue('showSpinner')}></UX>
                <UX type="para" id="opensmodal" className="sr-only">{appConstant.opensamodal}</UX>
                <span
                    id="advocateInvoiceStatusMessage"
                    className="sr-only"
                    role="alert"
                    aria-live="assertive"
                    aria-atomic="true"></span>
                <UX type="row" className="pb-3" showIf={isNUllOrUndefined(AppContext.model.getValue('rowData.processInstanceId'))}>
                    <GenericWorkflowButtons sourcePage="/Advocacy/AdvocacyInvoice"></GenericWorkflowButtons>
                </UX>
                <UX type="row" className="ux-row-center">
                    <UX type="column" className="ux-col-12">
                        <UX type="row" className="d-inline-block w-100 subtitle2Border">
```

---

## ADA FIX (customspinner) from app/src/Pages/Workflows/YearlyNegligence/Protest/RedeterminationNonResponsiveness/#index.root.jsx
BEFORE:
```jsx
                AppContext.model.setValue('evaluateDecisionStatus', AppContext.model.getValue('saveProtestWkflViewModel.status'));
            }
            else {
                AppContext.model.setValue('evaluateDecisionStatus', '');
            }
        }
    }

    return (
        <UX type="page" readOnlyMode={SecureComponent()} className="dtmb-page-container" ref-table-list="YESNO">
            <UX type="card" readOnlyMode={AppContext.model.getValue('wkflstatus')}>
            <UX type="column" className="col-sm-12">
                        <UX type="section" sectionType="span" className="sr-only" role="status" aria-live="polite" aria-atomic="true">
                            {AppContext.model.getValue('evaluationAnnouncement')}
                        </UX>
                    </UX>
                <UX type="customspinner" loading={AppContext.model.getValue('showSpinner')} />
                <UX type="row" className="ux-col-md-18">
                    <WorkFlowButtons
                        fromInbox={AppContext.model.getValue('fromInbox')}
                        rowData={AppContext.model.getValue('rowData')}
                        showIf={!AppContext.model.getValue('closedFlag')}
```
AFTER (ADA compliant):
```jsx
                AppContext.model.setValue('evaluateDecisionStatus', AppContext.model.getValue('saveProtestWkflViewModel.status'));
            }
            else {
                AppContext.model.setValue('evaluateDecisionStatus', '');
            }
        }
        UXPage.clearValidations();
    }

    return (
        <UX type="page" readOnlyMode={SecureComponent()} className="dtmb-page-container" ref-table-list="YESNO">
            <UX type="card" readOnlyMode={AppContext.model.getValue('wkflstatus')}>
                <UX type="column" className="col-sm-12">
                    <UX type="section" sectionType="span" className="sr-only" role="status" aria-live="polite" aria-atomic="true">
                        {AppContext.model.getValue('evaluationAnnouncement')}
                    </UX>
                </UX>
                <UX type="customspinner" loading={AppContext.model.getValue('showSpinner')} />
                <UX type="row" className="ux-col-md-18">
                    <WorkFlowButtons
                        fromInbox={AppContext.model.getValue('fromInbox')}
                        rowData={AppContext.model.getValue('rowData')}
                        showIf={!AppContext.model.getValue('closedFlag')}
```

---

## ADA FIX (customspinner) from app/src/Pages/Workflows/YearlyNegligence/Protest/RedeterminationNonResponsiveness/#index.root.jsx
BEFORE:
```jsx
        }
    }

    return (
        <UX type="page" readOnlyMode={SecureComponent()} className="dtmb-page-container" ref-table-list="YESNO">
            <UX type="card" readOnlyMode={AppContext.model.getValue('wkflstatus')}>
                <UX type="customspinner" loading={AppContext.model.getValue('showSpinner')} />
                <UX type="row" className="ux-col-md-18">
                    <WorkFlowButtons
                        fromInbox={AppContext.model.getValue('fromInbox')}
                        rowData={AppContext.model.getValue('rowData')}
                        showIf={!AppContext.model.getValue('closedFlag')}
```
AFTER (ADA compliant):
```jsx
        }
    }

    return (
        <UX type="page" readOnlyMode={SecureComponent()} className="dtmb-page-container" ref-table-list="YESNO">
            <UX type="card" readOnlyMode={AppContext.model.getValue('wkflstatus')}>
            <UX type="column" className="col-sm-12">
                        <UX type="section" sectionType="span" className="sr-only" role="status" aria-live="polite" aria-atomic="true">
                            {AppContext.model.getValue('evaluationAnnouncement')}
                        </UX>
                    </UX>
                <UX type="customspinner" loading={AppContext.model.getValue('showSpinner')} />
                <UX type="row" className="ux-col-md-18">
                    <WorkFlowButtons
                        fromInbox={AppContext.model.getValue('fromInbox')}
                        rowData={AppContext.model.getValue('rowData')}
                        showIf={!AppContext.model.getValue('closedFlag')}
```

---

## ADA FIX (customspinner) from app/src/Pages/AppealReqInfo/#index.root.jsx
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

## ADA FIX (customspinner) from app/src/Pages/RTAAContinuedClaim/TAATrainingCertification/#index.root.jsx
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

## ADA FIX (customspinner) from app/src/Pages/ClaimantLogin/Identification/#index.root.jsx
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

## ADA FIX (customspinner) from app/src/Pages/ViewAndMaintain/TRA/EmployerSearch/#index.root.jsx
BEFORE:
```jsx
                taaEmprId: AppContext.model.getValue('taaEmployerId'),
            },
        });
    };

    const announceToScreenReader = (message, elementId = 'empr-announcement') => {
                const para = document.createElement('span');
                para.setAttribute('class', 'sr-only');
                para.id = 'searchreset';
                para.innerHTML = message;
                para.setAttribute('aria-live', 'assertive');
                para.setAttribute('role', 'alert');
                document.querySelector('body').appendChild(para);
        
                setTimeout(() => {
                    const element = document.querySelector('#searchreset');
                    if (element) {
                        element.remove();
                    }

                    if (document.getElementById('searchemployer')) {
                        document.getElementById('searchemployer').focus();
                    }
                }, 1000);
    };
    return (
        <UX type="section" sectionType="div">
            <UX type="customspinner" loading={AppContext.model.getValue('showSpinner')}></UX>
            <UX type="card" body-class="align-items-stretch">
                <UX type="row" className="d-inline-block w-100 subtitle2Border mb-3">
```
AFTER (ADA compliant):
```jsx
                taaEmprId: AppContext.model.getValue('taaEmployerId'),
            },
        });
    };

    const announceToScreenReader = (message, elementId = 'empr-announcement') => {
        const para = document.createElement('span');
        para.setAttribute('class', 'sr-only');
        para.id = 'searchreset';
        para.innerHTML = message;
        para.setAttribute('aria-live', 'assertive');
        para.setAttribute('role', 'alert');
        document.querySelector('body').appendChild(para);

        setTimeout(() => {
            const element = document.querySelector('#searchreset');
            if (element) {
                element.remove();
            }

            if (document.getElementById('searchemployer')) {
                document.getElementById('searchemployer').focus();
            }
        }, 1000);
    };
    return (
        <UX type="section" sectionType="div">
            <UX type="customspinner" loading={AppContext.model.getValue('showSpinner')}></UX>
            <UX type="card" body-class="align-items-stretch">
                <UX type="row" className="d-inline-block w-100 subtitle2Border mb-3">
```

---

## ADA FIX (customspinner) from app/src/Pages/ClaimantLogin/Identification/#index.root.jsx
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

## ADA FIX (customspinner) from app/src/Pages/ClaimantLogin/Identification/#index.root.jsx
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

## ADA FIX (customspinner) from app/src/Pages/ClaimantHome/#Index.root.jsx
BEFORE:
```jsx
            readOnlyMode={SecureComponent()}
            ref-table-list="CLAIM_STATUS_CD,ISSUE_TYPES,ISSUE_SUB_TYPES,STATUS_CODES,PRGM_CTG_CD">
            <UX
                type="customspinner"
                loading={AppContext.model.getValue('showSpinner')}
                position="global"></UX>
                <span
            id="claimantLoadingAnnouncement"
            role="status"
            aria-live="assertive"
            aria-atomic="true"
            className="sr-only"
            >{AppContext.model.getValue('loadingAnnouncement')}</span
        >
            <LockedClaimantPopUp showIf={AppContext.model.getValue('showLockedMessage') === true} />
            <UX
                type="row"
                className="ux-col-xl-12 w-100 p-0"
                showIf={
                    AppContext.model.getValue('showclaiminfo') &&
```
AFTER (ADA compliant):
```jsx
            readOnlyMode={SecureComponent()}
            ref-table-list="CLAIM_STATUS_CD,ISSUE_TYPES,ISSUE_SUB_TYPES,STATUS_CODES,PRGM_CTG_CD">
            <UX
                type="customspinner"
                loading={AppContext.model.getValue('showSpinner')}
                position="global"></UX>
            <span
                id="claimantLoadingAnnouncement"
                role="status"
                aria-live="assertive"
                aria-atomic="true"
                className="sr-only"
            >{AppContext.model.getValue('loadingAnnouncement')}</span
            >
            <LockedClaimantPopUp showIf={AppContext.model.getValue('showLockedMessage') === true} />
            <UX
                type="row"
                className="ux-col-xl-12 w-100 p-0"
                showIf={
                    AppContext.model.getValue('showclaiminfo') &&
```

---

## ADA FIX (customspinner) from app/src/Pages/ViewAndMaintain/TRA/GeneralInformationScreen/#index.root.jsx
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

## ADA FIX (customspinner) from app/src/Pages/Appeal/AppealCaseFolderClaimant/#index.root.jsx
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

## ADA FIX (customspinner) from app/src/Pages/Bam/SummaryOfInvestigation/#Index.root.jsx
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

## ADA FIX (customspinner) from app/src/Pages/ClaimantLogin/Identification/#index.root.jsx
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

## ADA FIX (customspinner) from app/src/Pages/ReactivateAccount/EmploymentDetails/MilitaryEmploymentDetails/#index.root.jsx
BEFORE:
```jsx
            });
        }
        AppContext.model.setValue('showSpinner', false);
    };
    return (
        <UX type="page" readOnlyMode={SecureComponent()} ref-table-list="YESNO,MILITARY_EMPLOYER,CHAR_SEP_RSN,PayGrade_Sep_CD">
            <UX type="customspinner" loading={AppContext.model.getValue('showSpinner')}></UX>
            <UX
                type="row"
                showIf={!AppContext.model.getValue('CollectEmprInfo.ShowIssueComponent')}>
                <UX type="section" showIf="{$$MilitaryEmprAdd}">
                    <UX type="row">
```
AFTER (ADA compliant):
```jsx
            });
        }
        AppContext.model.setValue('showSpinner', false);
    };
    return (
        <UX type="page" readOnlyMode={SecureComponent()} ref-table-list="YESNO,MILITARY_EMPLOYER,CHAR_SEP_RSN,PayGrade_Sep_CD">
            <UX
                type="section"
                sectionType="span"
                className="sr-only"
                role="status"
                aria-live="polite"
                aria-atomic="true">
                {dd214Announcement}
            </UX>
            <UX type="customspinner" loading={AppContext.model.getValue('showSpinner')}></UX>
            <UX
                type="row"
                showIf={!AppContext.model.getValue('CollectEmprInfo.ShowIssueComponent')}>
                <UX type="section" showIf="{$$MilitaryEmprAdd}">
                    <UX type="row">
```

---

## ADA FIX (customspinner) from app/src/Pages/Revenue/BenefitChargeActivities/ExternalClaimantSearch/Index.jsx
BEFORE:
```jsx
        AppContext.model.setValue('ShowSearchResults', false);
        AppContext.model.setValue('externalSearch.ssnEnabled', false);
        AppContext.model.setValue('externalSearch.firstNameEnabled', false);
        AppContext.model.setValue('externalSearch.lastNameEnabled', false);
        UXPage.clearValidations();

        const element = document.querySelector('#resetid');
        if (element) {
            element.remove();
        }
        const para = document.createElement('span');
        para.setAttribute('class', 'sr-only');
        para.id = 'resetid';
        para.innerText = Util.getLabelValue('resetannoucement');
        para.setAttribute("aria-live", "assertive");
        para.setAttribute("role", "alert");
        document.querySelector('body').prepend(para);

        document.getElementById("ssnlbl").focus();
    };

    return (
        <UX type="page">
            <UX type="card">
                <UX type="customspinner" loading={AppContext.model.getValue('showSpinner')}></UX>
```
AFTER (ADA compliant):
```jsx
        AppContext.model.setValue('ShowSearchResults', false);
        AppContext.model.setValue('externalSearch.ssnEnabled', false);
        AppContext.model.setValue('externalSearch.firstNameEnabled', false);
        AppContext.model.setValue('externalSearch.lastNameEnabled', false);
        UXPage.clearValidations();


        const para = document.createElement('span');
        para.setAttribute('class', 'sr-only');
        para.id = 'searchreset';
        para.innerText = Util.getLabelValue('resetannoucement');
        para.setAttribute('aria-live', 'assertive');
        para.setAttribute('role', 'alert');
        document.querySelector('body').appendChild(para);
        setTimeout(() => {

            const element = document.querySelector('#searchreset');
            if (element) {
                element.remove();
            }
            document.getElementById("ssnlbl").focus();
        }, 1000);
    };

    return (
        <UX type="page">
            <UX type="card">
                <UX type="customspinner" loading={AppContext.model.getValue('showSpinner')}></UX>
```

---

## ADA FIX (customspinner) from app/src/Pages/ProcessCollectionPayment/DepositPaymentEntryIRORA/#index.root.jsx
BEFORE:
```jsx
            {(rowData.itemsCount && rowData.itemsCount > 0)
                ? rowData.itemsCount
                : Lift.Application.AppConstants.notapplicable}
        </UX>
    );

    return (
        <>
            <UX type="page" readOnlyMode={SecureComponent()} ref-table-list="STATE_PRVNC" className="dtmb-page-layout">
                <UX type="card">
                    <UX
                        type="customspinner"
```
AFTER (ADA compliant):
```jsx
            {(rowData.itemsCount && rowData.itemsCount > 0)
                ? rowData.itemsCount
                : Lift.Application.AppConstants.notapplicable}
        </UX>
    );

    const headerformatter = (column, colIndex) => {
        return (
            <th
                role="columnheader"
                scope="col"
                data-field="{column.datafield}"
                aria-sort="none"
                tabindex="0"
                aria-label="{column.text} sortable"
                class="sortable">
                {column.text}
                <span class="order-4"></span>
            </th>
        );
    };

    return (
        <>
            <UX type="page" readOnlyMode={SecureComponent()} ref-table-list="STATE_PRVNC" className="dtmb-page-layout">
                <UX type="card">
                    <UX
                        type="customspinner"
```

---

## ADA FIX (customspinner) from app/src/Pages/Revenue/BenefitChargeActivities/ExternalClaimantSearch/Index.jsx
BEFORE:
```jsx
        AppContext.model.setValue('ShowSearchResults', false);
        AppContext.model.setValue('externalSearch.ssnEnabled', false);
        AppContext.model.setValue('externalSearch.firstNameEnabled', false);
        AppContext.model.setValue('externalSearch.lastNameEnabled', false);
        UXPage.clearValidations();

        const resettext = document.getElementById('resetannoucmenetid');
        if (resettext) {
            resettext.textContent = '';
            setTimeout(() => {
                resettext.textContent = Util.getLabelValue('resetannoucement');
                const searchInput = document.getElementById('ssnlbl');
                if (searchInput) {
                    searchInput.focus();
                }
                setTimeout(() => {
                    resettext.textContent = '';
                }, 2000);
            }, 100);
        }
    };

    return (
        <UX type="page">
            <UX type="card">
                <UX type="customspinner" loading={AppContext.model.getValue('showSpinner')}></UX>
```
AFTER (ADA compliant):
```jsx
        AppContext.model.setValue('ShowSearchResults', false);
        AppContext.model.setValue('externalSearch.ssnEnabled', false);
        AppContext.model.setValue('externalSearch.firstNameEnabled', false);
        AppContext.model.setValue('externalSearch.lastNameEnabled', false);
        UXPage.clearValidations();

        const element = document.querySelector('#resetid');
        if (element) {
            element.remove();
        }
        const para = document.createElement('span');
        para.setAttribute('class', 'sr-only');
        para.id = 'resetid';
        para.innerText = Util.getLabelValue('resetannoucement');
        para.setAttribute("aria-live", "assertive");
        para.setAttribute("role", "alert");
        document.querySelector('body').prepend(para);

        document.getElementById("ssnlbl").focus();
    };

    return (
        <UX type="page">
            <UX type="card">
                <UX type="customspinner" loading={AppContext.model.getValue('showSpinner')}></UX>
```

---

## ADA FIX (customspinner) from app/src/Pages/Benefits/NonMonetary/AppealConfirmation/#index.root.jsx
BEFORE:
```jsx
            }
        } finally {
            AppContext.model.setValue('showSpinner', false);
        }
    };

    return (
        <UX
            type="page" readOnlyMode={SecureComponent()}
            ref-table-list="ADDITIONAL_PREFERRED_LANGUAGES_FOR_APPEAL,PREFERRED_LANGUAGES,YESNO,ADDITIONAL_PREFERRED_LANGUAGES">
            <UX type="customspinner" loading={AppContext.model.getValue('showSpinner')}></UX>
            <UX type="card">
```
AFTER (ADA compliant):
```jsx
            }
        } finally {
            AppContext.model.setValue('showSpinner', false);
        }
    };

    const RepRowDelete = (_index, row) => {
        return (
            <UX
                id={`delete_${row.id}`}
                name="test"
                arialabel={Util.getLabelValue('removehdr') + " " + row.partyNA + " " + row.partyLastNA + " " + Util.getLabelValue('deleteattorneyarialabel1') + " " + Util.getLabelValue('firmnamehdr') + " " + row.firmNA ?? Util.getLabelValue('notavailble') + " " + Util.getLabelValue('deleteattorneyarialabel2') + " " + Util.getLabelValue('additionalrepresentationhdr') + " " + Util.getLabelValue('deleteattorneyarialabel3')}
                className="icon-primary cursor-pointer deletebutton ml-3"
                useAriaTag="true"
                tabIndex="0"
                type="button"
                symbol="far fa-trash-alt"
                click={() => {
                    deleteNote(row);
                }}></UX>
        );
    };
    const deleteNote = (row) => {
        AppContext.model.setValue('showSpinner', true);
        let rowData = [...AppContext.model.getValue('additionalRepDetails')];
        rowData = rowData.filter((x) => x.id !== row.id);
        AppContext.model.setValue('additionalRepDetails', rowData);
        AppContext.model.setValue('showSpinner', false);
    };

    return (
        <UX
            type="page" readOnlyMode={SecureComponent()}
            ref-table-list="ADDITIONAL_PREFERRED_LANGUAGES_FOR_APPEAL,PREFERRED_LANGUAGES,YESNO,ADDITIONAL_PREFERRED_LANGUAGES">
            <UX type="customspinner" loading={AppContext.model.getValue('showSpinner')}></UX>
            <UX type="card">
```

---

## ADA FIX (customspinner) from app/src/Pages/Benefits/Claims/DUA/AnnualIncomeTaxForm/#index.root.jsx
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

## ADA FIX (customspinner) from app/src/Pages/Benefits/Workshare/ModifyWorksharePlan/#index.root.jsx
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

## ADA FIX (customspinner) from app/src/Pages/Benefits/Claims/RTAAContinuedClaim/TAATrainingCertification/#index.root.jsx
BEFORE:
```jsx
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
                                <UX type="para" labelKey="requiredinstructionaltext"></UX>
```
AFTER (ADA compliant):
```jsx
    };

    return (
        <UX type="section" sectionType="div">
            <UX type="customspinner" loading={AppContext.model.getValue('showSpinner')}></UX>
            <UX type="card" body-class="align-items-stretch">

                
                <UX type="section" sectionType="div" className="sr-only" role="status" aria-live="polite" aria-atomic="true">
                    {AppContext.model.getValue(SR_STATUS_PATH)}
                </UX>

                <UX type="row" className="col-xl-12 justify-content-center">
                    <UX type="column" className="pl-0 ux-col-xs12">
                        <UX type="header" size="1" className="ml-4" labelKey="traincert"></UX>
                        <UX type="row" className="ml-4">
                            <UX type="column">
                                <UX type="para" labelKey="requiredinstructionaltext"></UX>
```

---

## ADA FIX (customspinner) from app/src/Pages/Benefits/Claims/ActivateExtAndDUA/ChargeRuleSet.jsx
BEFORE:
```jsx
                <UX type="customspinner" loading={AppContext.model.getValue('showSpinner')}></UX>
                <UX type="row" className="ux-row-center">
                    <UX type="column">
                        <UX type="row" className="d-inline-block w-100 subtitle2Border">
                            <UX type="header" labelKey="sectionheader1"></UX>
                        </UX>

                        <UX type="row" className="align-items-center mt-3">
                            <UX type="column" className="col-12 col-sm-6 p-0 me-1 text-right pr-1">
                                <UX type="label" className="kv-label" labelKey="prgrmtype"></UX>
                            </UX>
                            <UX type="column" className="col-12 col-sm-6 p-0 mb-1 text-left">
                                <UX type="label" className="sr-only" labelKey="prgrmtype"></UX>
```
AFTER (ADA compliant):
```jsx
                <UX type="customspinner" loading={AppContext.model.getValue('showSpinner')}></UX>
                <UX type="row" className="ux-row-center">
                    <UX type="column">
                        <UX type="row" className="d-inline-block w-100 subtitle2Border">
                            <UX type="header" labelKey="sectionheader1"></UX>
                        </UX>
                        <div id="statusMessage" aria-live="polite" className='sr-only'></div>
                        <div id="cancelstatusMessage" aria-live="polite" className='sr-only'></div>
                        <UX type="row" className="align-items-center mt-3">
                            <UX type="column" className="col-12 col-sm-6 p-0 me-1 text-right pr-1">
                                <UX type="label" className="kv-label" labelKey="prgrmtype"></UX>
                            </UX>
                            <UX type="column" className="col-12 col-sm-6 p-0 mb-1 text-left">
                                <UX type="label" className="sr-only" labelKey="prgrmtype"></UX>
```

---

## ADA FIX (customspinner) from app/src/Pages/Benefits/Claims/Bam/GenerateSample/#Index.root.jsx
BEFORE:
```jsx
                setTimeout(() => {
                    resettext.textContent = '';
                }, 2000);
            }, 100);
        }

        document.getElementById('randompaidclaimlbl').focus();
    };
    return (
        <UX type="page" readOnlyMode={SecureComponent()}>
            <UX type="card" className="dtmb-page-container">
                <UX type="customspinner" loading={AppContext.model.getValue('showSpinner')}></UX>
                <UX type="row" className="col-xl-12 col-md-12 col-sm-12 justify-content-center dtmb-header-spacing">
```
AFTER (ADA compliant):
```jsx
                setTimeout(() => {
                    resettext.textContent = '';
                }, 2000);
            }, 100);
        }

        if (resetAnnoucement) {
           
            const para = document.createElement('span');
            para.setAttribute('class', 'sr-only');
            para.id = 'resetaria';
            para.innerHTML = Util.getLabelValue('reset') + " " + Util.getLabelValue('search');
            para.setAttribute('aria-live', 'assertive');
            para.setAttribute('role', 'alert');
            document.querySelector('body').appendChild(para);
    
    
            setTimeout(() => {
                const element = document.querySelector('#resetaria');
                if (element) {
                    element.remove();
                        }
    
            }, 1000);
    
            const focusElement = document.getElementById('year');
            if(focusElement){
                focusElement.focus();
            }
        }
    };
    return (
        <UX type="page" readOnlyMode={SecureComponent()}>
            <UX type="card" className="dtmb-page-container">
                <UX type="customspinner" loading={AppContext.model.getValue('showSpinner')}></UX>
                <UX type="row" className="col-xl-12 col-md-12 col-sm-12 justify-content-center dtmb-header-spacing">
```

---

## ADA FIX (customspinner) from app/src/Pages/Benefits/Claims/Bam/GenerateCorespondence/Index.jsx
BEFORE:
```jsx
    return (
        <UX
            type="page" readOnlyMode={SecureComponent()}
            ref-table-list="BAM_CORRESPONDENCE_DROPDOWN_ELEMENTS,BAM_CORRESPONDENCE_RADIO_ELEMENTS_BDCWIPC,BAM_CORRESPONDENCE_RADIO_ELEMENTS_MDNSSDPC,BAM_INTERVIEW_TIME,BAM_GUVCORRES_DAY,WKFL_SAMPLE_BAM_CD,COUNTY">
            <UX type="customspinner" loading={AppContext.model.getValue('showSpinner')} />

            <UX type="card">
                <UX type="row" className="col-xl-12 col-md-12 col-sm-12">
                    <UX type="column">
                        <UX type="row" className="d-inline-block w-100 subtitle2Border">
                            <UX
                                type="header"
```
AFTER (ADA compliant):
```jsx
    return (
        <UX
            type="page" readOnlyMode={SecureComponent()}
            ref-table-list="BAM_CORRESPONDENCE_DROPDOWN_ELEMENTS,BAM_CORRESPONDENCE_RADIO_ELEMENTS_BDCWIPC,BAM_CORRESPONDENCE_RADIO_ELEMENTS_MDNSSDPC,BAM_INTERVIEW_TIME,BAM_GUVCORRES_DAY,WKFL_SAMPLE_BAM_CD,COUNTY">
            <UX type="customspinner" loading={AppContext.model.getValue('showSpinner')} />

            <p className="sr-only" id="opensamodalidbutton" aria-hidden="true">
                {Util.getLabelValue('opensamodal')}
            </p>

            <UX type="card">
                <UX type="row" className="col-xl-12 col-md-12 col-sm-12">
                    <UX type="column">
                        <UX type="row" className="d-inline-block w-100 subtitle2Border">
                            <UX
                                type="header"
```