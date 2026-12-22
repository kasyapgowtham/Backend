# ADA examples for Lift <UX type="modal">

---

## ADA FIX (modal) from app/src/Pages/Revenue/BenefitChargeActivities/ClaimantSearch/#Index.root.jsx
BEFORE:
```jsx
                                claimeffectivedate: formatDate,
                                total: formatTotal,
                            }}
                            customSortFunctions={{
                                claimeffectivedate: customDateSort
                            }}
                            className="table no-overflow middle-align-content border-top"
                            responsive></UX>
                    </UX>
                </UX>
            </UX>
            <p id="adjustmentconf" aria-hidden="true" class="sr-only searcherromodal"></p>   
            <UX type="modal" isOpen={openModal} ariaLabelledby="adjustmentconf">
                <SearchErrorModal UXPage={UXPage} openModal={openModal} setOpenModal={setOpenModal} />
            </UX>
        </UX>
    );
});
```
AFTER (ADA compliant):
```jsx
                                claimeffectivedate: formatDate,
                                total: formatTotal,
                            }}
                            customSortFunctions={{
                                claimeffectivedate: customDateSort
                            }}
// eslint-disable-next-line react/jsx-no-duplicate-props
                            className="table no-overflow middle-align-content border-top"
// eslint-disable-next-line react/jsx-no-duplicate-props
                            responsive></UX>
                    </UX>
                </UX>
            </UX>
            <p id="adjustmentconf" aria-hidden="true" class="sr-only searcherromodal"></p>
            <UX type="modal" isOpen={openModal} ariaLabelledby="adjustmentconf">
                <SearchErrorModal UXPage={UXPage} openModal={openModal} setOpenModal={setOpenModal} />
            </UX>
        </UX>
    );
});
```

---

## ADA FIX (modal) from app/src/Pages/Bam/GenerateCorespondence/Index.jsx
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

## ADA FIX (modal) from app/src/Pages/IB6PaperBillDataEntry/#index.root.jsx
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

## ADA FIX (modal) from app/src/Pages/RTAA/EligibilityBenefitInformation/Index.jsx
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

## ADA FIX (modal) from app/src/Pages/RTAA/RTAAInfo/Index.jsx
BEFORE:
```jsx
                sizePerPageRenderer: sizePerPageRenderer,
                pageListRenderer: pageListRenderer
            },
        },
    };

    return (
        <UX
            type="modal"
            className="ux-col-lg-8"
            isOpen={AppContext.model.getValue('showRTAAInfoModel')}
            requestClose={() => { closeRTAAInfoModel(); }}>
```
AFTER (ADA compliant):
```jsx
                sizePerPageRenderer: sizePerPageRenderer,
                pageListRenderer: pageListRenderer
            },
        },
    };

    useEffect(() => {
        setTimeout(() => {
            const items = document.querySelectorAll('.react-bootstrap-table-pagination-list');
            const labels = [
                Util.getLabelValue('tariningheader') + " " + Util.getLabelValue('pagination'),
                Util.getLabelValue('separatingempdetails') + " " + Util.getLabelValue('pagination'),
                Util.getLabelValue('reemploymentdetails') + " " + Util.getLabelValue('pagination'),
            ];

            items.forEach(function (item, index) {
                if (labels[index]) {
                    item.setAttribute('aria-label', labels[index]);
                }
            });
        }, 500);
    }, []);

    const lastdayworked = () => {
        return isValueNullOrEmptyOrUndefined(AppContext.model.getValue('2ndModel.lstDayWrkd')) ? Util.getLabelValue('notavailble') : AppContext.model.getValue('2ndModel.lstDayWrkd')
    }
    return (
        <UX
            type="modal"
            className="ux-col-lg-8"
            isOpen={AppContext.model.getValue('showRTAAInfoModel')}
            requestClose={() => { closeRTAAInfoModel(); }}>
```

---

## ADA FIX (modal) from app/src/Pages/RTAA/Certification/#index.root.jsx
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

## ADA FIX (modal) from app/src/Pages/RTAA/DataPrivacy/Index.jsx
BEFORE:
```jsx
                        <UX
                            type="modal"
                            className="ux-col-lg-6"
                            isOpen={showDataPrivacyModal}
                            role="dialog"
                            aria-modal="true"
                            aria-label="Data Privacy Authorization Dialog"
                            aria-labelledby="dataPrivacyDialogTitle"
                            requestClose={() => { AppContext.model.setValue('showDataPrivacyModal', false) }}>
                            <UX type="page" readOnlyMode={SecureComponent()}>
                                <UX type="section" id="dataPrivacyDialogContainer" tabIndex="-1">
                                    <UX type="row" className="border-bottom data-privacy-modal-header">
                                        <UX type="column" className="data-privacy-modal-title">
```
AFTER (ADA compliant):
```jsx
                        <UX
                            type="modal"
                            className="ux-col-lg-6"
                            isOpen={showDataPrivacyModal}
                            role="dialog"
                            aria-modal="true"
                            aria-label={Util.getLabelValue('opensamodal')}
                            aria-labelledby="dataPrivacyDialogTitle"
                            requestClose={() => { AppContext.model.setValue('showDataPrivacyModal', false) }}>
                            <UX type="page" readOnlyMode={SecureComponent()}>
                                <UX type="section" id="dataPrivacyDialogContainer" tabIndex="-1">
                                    <UX type="row" className="border-bottom data-privacy-modal-header">
                                        <UX type="column" className="data-privacy-modal-title">
```

---

## ADA FIX (modal) from app/src/Pages/Appeal/DeleteAppealCaseDocument/#index.root.jsx
BEFORE:
```jsx
        } finally {
            AppContext.model.setValue('showSpinner', false);
        }
    };
    return (
        <UX type="page" readOnlyMode={SecureComponent()}>
            <UX type="modal" isOpen={AppContext.model.getValue('showElementpopup')} requestClose={() => { closeConfirmationModal(); }}>
                <DeleteAppealCaseDocumentModal
                    closeConfirmationModal={closeConfirmationModal}
                    deleteAppeal={deleteAppeal}
                    UXPage={UXPage}
                />
            </UX>
```
AFTER (ADA compliant):
```jsx
        } finally {
            AppContext.model.setValue('showSpinner', false);
        }
    };
    return (
        <UX type="page" readOnlyMode={SecureComponent()}>
            <UX type="modal" isOpen={AppContext.model.getValue('showElementpopup')} requestClose={() => { closeConfirmationModal(); }}
                ariaLabelledby="delaplcasedochdrid">
                <DeleteAppealCaseDocumentModal
                    closeConfirmationModal={closeConfirmationModal}
                    deleteAppeal={deleteAppeal}
                    UXPage={UXPage}
                />
            </UX>
```

---

## ADA FIX (modal) from app/src/Pages/Appeal/WithdrawAppealConfirmation/#index.root.jsx
BEFORE:
```jsx
            AppContext.model.setValue('showSpinner', false);
        }
    };

    return (
        <UX type="page" readOnlyMode={SecureComponent()}>
              <UX type="modal" isOpen={AppContext.model.getValue('showElementpopup')} ariaLabelledby={Util.getLabelValue('wthdrwhdr')} requestClose={() =>

                            AppContext.model.setValue('showElementpopup', false)
             }>
                <WithdrawAppealConfimationModal
                    closeConfirmationModal={closeConfirmationModal}
                    withdrawAppeal={withdrawAppeal}
                    UXPage={UXPage}
                />
            </UX>
```
AFTER (ADA compliant):
```jsx
            AppContext.model.setValue('showSpinner', false);
        }
    };

    return (
        <UX type="page" readOnlyMode={SecureComponent()}>
            <UX type="modal" isOpen={AppContext.model.getValue('showElementpopup')} ariaLabelledby={Util.getLabelValue('wthdrwhdr')} requestClose={() =>

                AppContext.model.setValue('showElementpopup', false)
            }>
                <WithdrawAppealConfimationModal
                    closeConfirmationModal={closeConfirmationModal}
                    withdrawAppeal={withdrawAppeal}
                    UXPage={UXPage}
                />
            </UX>
```

---

## ADA FIX (modal) from app/src/Pages/RTAA/GettingStartedScreen/Index.jsx
BEFORE:
```jsx
        window.open(url, '_blank');
    };

    return (
        <UX type="page" readOnlyMode={SecureComponent()}>
            <UX type="row" className="ux-row-center">
            <p className="sr-only" id="opensamodalid" aria-hidden="true" tabIndex="-1">
                {Util.getLabelValue('opensamodal')}
            </p>
            <p className="sr-only" id="openstabid" aria-hidden="true" tabIndex="-1">
                {Util.getLabelValue('openstab')}
            </p>
                <UX type="column" className="col-8">
                    <UX type="card">
                        <UX
                            type="modal"
                            className="ux-col-lg-6"
                            isOpen={AppContext.model.getValue('showGettingStartedModal')}
```
AFTER (ADA compliant):
```jsx
        window.open(url, '_blank');
    };

    return (
        <UX type="page" readOnlyMode={SecureComponent()}>
            <UX type="row" className="ux-row-center">
                <p className="sr-only" id="opensamodalid" aria-hidden="true" tabIndex="-1">
                    {Util.getLabelValue('opensamodal')}
                </p>
                <p className="sr-only" id="openstabid" aria-hidden="true" tabIndex="-1">
                    {Util.getLabelValue('openstab')}
                </p>
                <UX type="column" className="col-8">
                    <UX type="card">
                        <UX
                            type="modal"
                            className="ux-col-lg-6"
                            isOpen={AppContext.model.getValue('showGettingStartedModal')}
```

---

## ADA FIX (modal) from app/src/Pages/Benefits/NonMonetary/DuplicateAppeal/#index.root.jsx
BEFORE:
```jsx
    const closeConfirmationModal = () => {
        AppContext.model.setValue('showElementpopup', false);
    };

    return (
        <UX type="page" readOnlyMode={SecureComponent()}>
            <UX type="modal" isOpen={AppContext.model.getValue('showElementpopup')} ariaLabelledby={AppContext.model.getValue(
                'duplappl')}>
                <DuplicateAppealModal
                    closeConfirmationModal={closeConfirmationModal}
                    UXPage={UXPage}
                />
            </UX>
        </UX>
```
AFTER (ADA compliant):
```jsx
    const closeConfirmationModal = () => {
        AppContext.model.setValue('showElementpopup', false);
    };

    return (
        <UX type="page" readOnlyMode={SecureComponent()}>
            <UX type="modal" isOpen={AppContext.model.getValue('showElementpopup')} ariaLabel={Util.getLabelValue('duplappl')}>
                <DuplicateAppealModal
                    closeConfirmationModal={closeConfirmationModal}
                    UXPage={UXPage}
                />
            </UX>
        </UX>
```

---

## ADA FIX (modal) from app/src/Pages/Benefits/NonMonetary/EligiblityMonetaryIssues/CreateNewIssue/#index.root.jsx
BEFORE:
```jsx
                />
            </UX>
            <UX type="modal" isOpen={AppContext.model.getValue('hyperlinkModel')}>
                <EmployerInformationModal closeConfirmation={closeConfirmation} UXPage={UXPage} />
            </UX>
            <p class="sr-only" id="previousdeterminationid" > {Util.getLabelValue('previousdetermination')} </p>
            <UX type="modal" isOpen={AppContext.model.getValue('previousdetermination')} ariaLabelledby="previousdeterminationid">
                <PreviousDeterminationErrorModal homePage={homePage} UXPage={UXPage} />
            </UX>
        </UX>
    );
});
export default withPage(pageConfig, NewIssueScreen);
```
AFTER (ADA compliant):
```jsx
                />
            </UX>
            <UX type="modal" isOpen={AppContext.model.getValue('hyperlinkModel')}>
                <EmployerInformationModal closeConfirmation={closeConfirmation} UXPage={UXPage} />
            </UX>
            <p class="sr-only" id="previousdeterminationid" > {Util.getLabelValue('previousdetermination')} </p>
            <UX type="modal" isOpen={AppContext.model.getValue('previousdetermination')} requestClose={() => { AppContext.model.setValue('previousdetermination', false) }} ariaLabelledby="previousdeterminationid">
                <PreviousDeterminationErrorModal homePage={homePage} UXPage={UXPage} />
            </UX>
        </UX>
    );
});
export default withPage(pageConfig, NewIssueScreen);
```

---

## ADA FIX (modal) from app/src/Pages/Benefits/NonMonetary/DuplicateAppeal/#index.root.jsx
BEFORE:
```jsx
                event.stopPropagation();
                AppContext.model.setValue('showElementpopup', false);
            }
        };
        window.addEventListener('keydown', handleEsc, true);
        return () => window.removeEventListener('keydown', handleEsc, true);
    }, []);

    const closeConfirmationModal = () => {
        AppContext.model.setValue('showElementpopup', false);
    };

    return (
        <UX type="page" readOnlyMode={SecureComponent()}>
            <UX type="modal" isOpen={AppContext.model.getValue('showElementpopup')} ariaLabelledby={Util.getLabelValue('duplappl')}>
                <DuplicateAppealModal
                    closeConfirmationModal={closeConfirmationModal}
                    UXPage={UXPage}
                />
            </UX>
        </UX>
```
AFTER (ADA compliant):
```jsx
                event.stopPropagation();
                AppContext.model.setValue('showElementpopup', false);
            }
        };
        window.addEventListener('keydown', handleEsc, true);
        return () => window.removeEventListener('keydown', handleEsc, true);

    }, []);

    const closeConfirmationModal = () => {
        AppContext.model.setValue('showElementpopup', false);
    };

    return (
        <UX type="page" readOnlyMode={SecureComponent()}>
            <UX type="modal" isOpen={AppContext.model.getValue('showElementpopup')} ariaLabelledby={AppContext.model.getValue(
                'duplappl')}>
                <DuplicateAppealModal
                    closeConfirmationModal={closeConfirmationModal}
                    UXPage={UXPage}
                />
            </UX>
        </UX>
```

---

## ADA COMPLIANT PATTERN (modal) from app\src\UXModule\ExperianAutoComplete\ExperianAutoComplete.jsx
```jsx
<UX type="modal" ariaLabelledby="manualheaderid" isOpen={showAddressComponent} requestClose={() => { setAddressComponent(false) }}>
```

---

## ADA COMPLIANT PATTERN (modal) from app\src\Pages\DuplicateAppeal\#index.root.jsx
```jsx
<UX type="modal" isOpen={AppContext.model.getValue('showElementpopup')} ariaLabel={Util.getLabelValue('duplappl')}>
```

---

## ADA COMPLIANT PATTERN (modal) from app\src\Pages\IB6PaperBillDataEntry\#index.root.jsx
```jsx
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
```

---

## ADA COMPLIANT PATTERN (modal) from app\src\Pages\OverpaymentHistory\#index.root.jsx
```jsx
<UX
                            type="modal"
                            className="ux-col-lg-6 overpayment-waiver-modal"
                            ariaLabel={Util.getLabelValue('overpayment_waiver_notice')}
                            isOpen={showOverpaymentWaiverNotice}
                            requestClose={closeOverpaymentWaiverNotice}
                        >
```

---

## ADA COMPLIANT PATTERN (modal) from app\src\Pages\RTAA\DataPrivacy\Index.jsx
```jsx
<UX
                            type="modal"
                            className="ux-col-lg-6"
                            isOpen={showDataPrivacyModal}
                            aria-label={Util.getLabelValue('opensamodal')}
                            aria-labelledby="dataPrivacyDialogTitle"
                            aria-describedby="dataPrivacyDialogDesc1 dataPrivacyDialogDesc2"
                            requestClose={() => { AppContext.model.setValue('showDataPrivacyModal', false) }}>
```

---

## ADA COMPLIANT PATTERN (modal) from app\src\Pages\RTAA\EligibilityBenefitInformation\Index.jsx
```jsx
<UX
            type="modal"
            className="ux-col-lg-6"
            isOpen={AppContext.model.getValue('showEligibilityBenefitInformationModal')}
            ariaLabelledby="eligibilityBenefitDialogTitle"
            requestClose={closeEligibilityBenefitInformationModal}
            onAfterOpen={handleAfterOpen}
        >
```

---

## ADA COMPLIANT PATTERN (modal) from app\src\Pages\RTAA\HowWillIBeNotified\Index.jsx
```jsx
<UX
            type="modal"
            ariaLabelledby="sronlyshowHowwill"
            className="ux-col-12 ux-col-sm-10 ux-col-md-8 ux-col-lg-6"
            isOpen={AppContext.model.getValue('showHowWillIBeNotifiedModel')}
            requestClose={() => { AppContext.model.setValue('showHowWillIBeNotifiedModel', false) }}
        >
```

---

## ADA COMPLIANT PATTERN (modal) from app\src\Pages\RTAA\ShouldIApply\Index.jsx
```jsx
<UX type="modal" ariaLabelledby="sronlyShouldIApplyModal" isOpen={AppContext.model.getValue('showShouldIApplyModal')}
            requestClose={() => { AppContext.model.setValue('showShouldIApplyModal', false) }}>
```

---

## ADA COMPLIANT PATTERN (modal) from app\src\Pages\RTAA\WebPageViewingTipsAndInstructions\Index.jsx
```jsx
<UX
            type="modal"
            className="ux-col-lg-6"
            ariaLabelledby="dialogHeader"
            isOpen={AppContext.model.getValue('showWebPageViewingTipsAndInstructionsModel')}
            requestClose={closeWebPageViewingTipsAndInstructionsModel}>
```

---

## ADA COMPLIANT PATTERN (modal) from app\src\Pages\RTAA\WhereCanIFindMonetaryDetermination\Index.jsx
```jsx
<UX
            type="modal"
            ariaLabelledby="wherecanifindid"
            className="ux-col-lg-6"
            isOpen={AppContext.model.getValue('showWhereCanIFindMonetaryDeterminationModal')}
            requestClose={() => { AppContext.model.setValue('showWhereCanIFindMonetaryDeterminationModal', false) }}>
```

---

## ADA COMPLIANT PATTERN (modal) from app\src\Pages\Revenue\EmployerHome\#Index.root.jsx
```jsx
<UX type="modal" ariaLabelledby="adjustmentconf" isOpen={AppContext.model.getValue('payrollVerificationModal.openPopup')} requestClose={() => { AppContext.model.setValue('payrollVerificationModal.openPopup', false) }}>
```

---

## ADA COMPLIANT PATTERN (modal) from app\src\Pages\Revenue\Search\OwnerOfficerSearch\#Index.root.jsx
```jsx
<UX type="modal" isOpen={openModal} ariaLabelledby="adjustmentconf">
```

---

## ADA COMPLIANT PATTERN (modal) from app\src\Pages\ManageRepayments\TransferPaymentSubmit\#index.root.jsx
```jsx
<UX
                    type="modal"
                    isOpen={isOpen}
                    ref={modalRef}
                    tabIndex={-1}
                    role="dialog"
                    aria-modal="true"
                    aria-label={Util.getLabelValue('paymenttransferred')}
                    onKeyDown={handleKeyDown}
                >
```

---

## ADA COMPLIANT PATTERN (modal) from app\src\Pages\EligiblityMonetaryIssues\CreateNewIssue\#index.root.jsx
```jsx
<UX type="modal" isOpen={AppContext.model.getValue('previousdetermination')} requestClose={() => { AppContext.model.setValue('previousdetermination', false) }} ariaLabelledby="previousdeterminationid">
```

---

## ADA COMPLIANT PATTERN (modal) from app\src\Pages\BAM\GenerateCorespondence\Index.jsx
```jsx
<UX type="modal" isOpen={AppContext.model.getValue('Generatecorres.Employers')}
                        requestClose={closeEmployerModal}
                        ariaLabelledBy="bam-employer-dialog-title">
```

---

## ADA COMPLIANT PATTERN (modal) from app\src\Pages\Appeal\DeleteAppealCaseDocument\#index.root.jsx
```jsx
<UX type="modal" isOpen={AppContext.model.getValue('showElementpopup')} requestClose={() => { closeConfirmationModal(); }}
                ariaLabelledby="delaplcasedochdrid">
```

---

## ADA COMPLIANT PATTERN (modal) from app\src\Pages\Appeal\DismissAppeal\#index.root.jsx
```jsx
<UX type="modal" isOpen={AppContext.model.getValue('showElement2popup')} requestClose={() => { AppContext.model.setValue('showElement2popup', false) }}
                            ariaLabelledby="header2Modal"
                        >
```

---

## ADA COMPLIANT PATTERN (modal) from app\src\Pages\Appeal\WithdrawAppealConfirmation\#index.root.jsx
```jsx
<UX type="modal" isOpen={AppContext.model.getValue('showElementpopup')} ariaLabelledby={Util.getLabelValue('wthdrwhdr')} requestClose={() =>

                AppContext.model.setValue('showElementpopup', false)
            }>
```

---

## ADA COMPLIANT PATTERN (modal) from app\src\Pages\Advocacy\AdvocacyInvoice\Index.jsx
```jsx
<UX type="modal" isOpen={AppContext.model.getValue('showAddNotesPopUp')} ariaLabelledBy="Addnoteshdr" requestClose={(props) => {
                            AppContext.model.setValue('showAddNotesPopUp', false)
                        }}>
```

---

## ADA COMPLIANT PATTERN (modal) from app\src\Pages\Advocacy\AdvocacyInvoice\Index.jsx
```jsx
<UX type="modal" isOpen={AppContext.model.getValue('showUpdateNotesPopUp')} ariaLabelledBy="updateNotehdr" requestClose={() => {
                            AppContext.model.setValue('showUpdateNotesPopUp', false)
                            UXPage.clearValidations();
                        }}>
```