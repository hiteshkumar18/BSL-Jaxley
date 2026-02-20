/* Created by Language version: 7.7.0 */
/* VECTORIZED */
#define NRN_VECTORIZED 1
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include "mech_api.h"
#undef PI
#define nil 0
#define _pval pval
// clang-format off
#include "md1redef.h"
#include "section_fwd.hpp"
#include "nrniv_mf.h"
#include "md2redef.h"
#include "nrnconf.h"
// clang-format on
#include "neuron/cache/mechanism_range.hpp"
static constexpr auto number_of_datum_variables = 2;
static constexpr auto number_of_floating_point_variables = 20;
namespace {
template <typename T>
using _nrn_mechanism_std_vector = std::vector<T>;
using _nrn_model_sorted_token = neuron::model_sorted_token;
using _nrn_mechanism_cache_range = neuron::cache::MechanismRange<number_of_floating_point_variables, number_of_datum_variables>;
using _nrn_mechanism_cache_instance = neuron::cache::MechanismInstance<number_of_floating_point_variables, number_of_datum_variables>;
using _nrn_non_owning_id_without_container = neuron::container::non_owning_identifier_without_container;
template <typename T>
using _nrn_mechanism_field = neuron::mechanism::field<T>;
template <typename... Args>
void _nrn_mechanism_register_data_fields(Args&&... args) {
  neuron::mechanism::register_data_fields(std::forward<Args>(args)...);
}
}
 
#if !NRNGPU
#undef exp
#define exp hoc_Exp
#if NRN_ENABLE_ARCH_INDEP_EXP_POW
#undef pow
#define pow hoc_pow
#endif
#endif
 
#define nrn_init _nrn_init__Izhi2003a
#define _nrn_initial _nrn_initial__Izhi2003a
#define nrn_cur _nrn_cur__Izhi2003a
#define _nrn_current _nrn_current__Izhi2003a
#define nrn_jacob _nrn_jacob__Izhi2003a
#define nrn_state _nrn_state__Izhi2003a
#define _net_receive _net_receive__Izhi2003a 
#define states states__Izhi2003a 
#define version version__Izhi2003a 
 
#define _threadargscomma_ _ml, _iml, _ppvar, _thread, _globals, _nt,
#define _threadargsprotocomma_ Memb_list* _ml, size_t _iml, Datum* _ppvar, Datum* _thread, double* _globals, NrnThread* _nt,
#define _internalthreadargsprotocomma_ _nrn_mechanism_cache_range* _ml, size_t _iml, Datum* _ppvar, Datum* _thread, double* _globals, NrnThread* _nt,
#define _threadargs_ _ml, _iml, _ppvar, _thread, _globals, _nt
#define _threadargsproto_ Memb_list* _ml, size_t _iml, Datum* _ppvar, Datum* _thread, double* _globals, NrnThread* _nt
#define _internalthreadargsproto_ _nrn_mechanism_cache_range* _ml, size_t _iml, Datum* _ppvar, Datum* _thread, double* _globals, NrnThread* _nt
 	/*SUPPRESS 761*/
	/*SUPPRESS 762*/
	/*SUPPRESS 763*/
	/*SUPPRESS 765*/
	 extern double *hoc_getarg(int);
 
#define t _nt->_t
#define dt _nt->_dt
#define a _ml->template fpfield<0>(_iml)
#define a_columnindex 0
#define b _ml->template fpfield<1>(_iml)
#define b_columnindex 1
#define c _ml->template fpfield<2>(_iml)
#define c_columnindex 2
#define d _ml->template fpfield<3>(_iml)
#define d_columnindex 3
#define f _ml->template fpfield<4>(_iml)
#define f_columnindex 4
#define g _ml->template fpfield<5>(_iml)
#define g_columnindex 5
#define Iin _ml->template fpfield<6>(_iml)
#define Iin_columnindex 6
#define taug _ml->template fpfield<7>(_iml)
#define taug_columnindex 7
#define thresh _ml->template fpfield<8>(_iml)
#define thresh_columnindex 8
#define erev _ml->template fpfield<9>(_iml)
#define erev_columnindex 9
#define fflag _ml->template fpfield<10>(_iml)
#define fflag_columnindex 10
#define u _ml->template fpfield<11>(_iml)
#define u_columnindex 11
#define V _ml->template fpfield<12>(_iml)
#define V_columnindex 12
#define gsyn _ml->template fpfield<13>(_iml)
#define gsyn_columnindex 13
#define Du _ml->template fpfield<14>(_iml)
#define Du_columnindex 14
#define DV _ml->template fpfield<15>(_iml)
#define DV_columnindex 15
#define Dgsyn _ml->template fpfield<16>(_iml)
#define Dgsyn_columnindex 16
#define v _ml->template fpfield<17>(_iml)
#define v_columnindex 17
#define _g _ml->template fpfield<18>(_iml)
#define _g_columnindex 18
#define _tsav _ml->template fpfield<19>(_iml)
#define _tsav_columnindex 19
#define _nd_area *_ml->dptr_field<0>(_iml)
 /* Thread safe. No static _ml, _iml or _ppvar. */
 static int hoc_nrnpointerindex =  -1;
 static _nrn_mechanism_std_vector<Datum> _extcall_thread;
 /* external NEURON variables */
 /* declaration of user functions */
 static double _hoc_version(void*);
 static int _mechtype;
extern void _nrn_cacheloop_reg(int, int);
extern void hoc_register_limits(int, HocParmLimits*);
extern void hoc_register_units(int, HocParmUnits*);
extern void nrn_promote(Prop*, int, int);
 
#define NMODL_TEXT 1
#if NMODL_TEXT
static void register_nmodl_text_and_filename(int mechtype);
#endif
 extern Prop* nrn_point_prop_;
 static int _pointtype;
 static void* _hoc_create_pnt(Object* _ho) { void* create_point_process(int, Object*);
 return create_point_process(_pointtype, _ho);
}
 static void _hoc_destroy_pnt(void*);
 static double _hoc_loc_pnt(void* _vptr) {double loc_point_process(int, void*);
 return loc_point_process(_pointtype, _vptr);
}
 static double _hoc_has_loc(void* _vptr) {double has_loc_point(void*);
 return has_loc_point(_vptr);
}
 static double _hoc_get_loc_pnt(void* _vptr) {
 double get_loc_point_process(void*); return (get_loc_point_process(_vptr));
}
 static void _hoc_setdata(void*);
 /* connect user functions to hoc names */
 static VoidFunc hoc_intfunc[] = {
 {0, 0}
};
 static Member_func _member_func[] = {
 {"loc", _hoc_loc_pnt},
 {"has_loc", _hoc_has_loc},
 {"get_loc", _hoc_get_loc_pnt},
 {"version", _hoc_version},
 {0, 0}
};
 /* declare global and static user variables */
 #define gind 0
 #define _gth 0
 /* some parameters have upper and lower limits */
 static HocParmLimits _hoc_parm_limits[] = {
 {0, 0, 0}
};
 static HocParmUnits _hoc_parm_units[] = {
 {0, 0}
};
 static double V0 = 0;
 static double delta_t = 0.01;
 static double gsyn0 = 0;
 static double u0 = 0;
 /* connect global user variables to hoc */
 static DoubScal hoc_scdoub[] = {
 {0, 0}
};
 static DoubVec hoc_vdoub[] = {
 {0, 0, 0}
};
 static double _sav_indep;
 extern void _nrn_setdata_reg(int, void(*)(Prop*));
 static void _setdata(Prop* _prop) {
 }
 static void _hoc_setdata(void* _vptr) { Prop* _prop;
 _prop = ((Point_process*)_vptr)->_prop;
   _setdata(_prop);
 }
 static void nrn_alloc(Prop*);
static void nrn_init(_nrn_model_sorted_token const&, NrnThread*, Memb_list*, int);
static void nrn_state(_nrn_model_sorted_token const&, NrnThread*, Memb_list*, int);
 static void nrn_cur(_nrn_model_sorted_token const&, NrnThread*, Memb_list*, int);
static void nrn_jacob(_nrn_model_sorted_token const&, NrnThread*, Memb_list*, int);
 
#define _watch_array _ppvar + 3 
 static void _watch_alloc(Datum*);
 extern void hoc_reg_watch_allocate(int, void(*)(Datum*)); static void _hoc_destroy_pnt(void* _vptr) {
   Prop* _prop = ((Point_process*)_vptr)->_prop;
   if (_prop) { _nrn_free_watch(_nrn_mechanism_access_dparam(_prop), 3, 2);}
   destroy_point_process(_vptr);
}
 
static int _ode_count(int);
static void _ode_map(Prop*, int, neuron::container::data_handle<double>*, neuron::container::data_handle<double>*, double*, int);
static void _ode_spec(_nrn_model_sorted_token const&, NrnThread*, Memb_list*, int);
static void _ode_matsol(_nrn_model_sorted_token const&, NrnThread*, Memb_list*, int);
 
#define _cvode_ieq _ppvar[5].literal_value<int>()
 static void _ode_matsol_instance1(_internalthreadargsproto_);
 /* connect range variables in _p that hoc is supposed to know about */
 static const char *_mechanism[] = {
 "7.7.0",
"Izhi2003a",
 "a",
 "b",
 "c",
 "d",
 "f",
 "g",
 "Iin",
 "taug",
 "thresh",
 "erev",
 "fflag",
 0,
 0,
 "u",
 "V",
 "gsyn",
 0,
 0};
 
 /* Used by NrnProperty */
 static _nrn_mechanism_std_vector<double> _parm_default{
     0.02, /* a */
     0.2, /* b */
     -65, /* c */
     2, /* d */
     5, /* f */
     140, /* g */
     10, /* Iin */
     1, /* taug */
     30, /* thresh */
     0, /* erev */
     1, /* fflag */
 }; 
 
 
extern Prop* need_memb(Symbol*);
static void nrn_alloc(Prop* _prop) {
  Prop *prop_ion{};
  Datum *_ppvar{};
  if (nrn_point_prop_) {
    _nrn_mechanism_access_alloc_seq(_prop) = _nrn_mechanism_access_alloc_seq(nrn_point_prop_);
    _ppvar = _nrn_mechanism_access_dparam(nrn_point_prop_);
  } else {
   _ppvar = nrn_prop_datum_alloc(_mechtype, 6, _prop);
    _nrn_mechanism_access_dparam(_prop) = _ppvar;
     _nrn_mechanism_cache_instance _ml_real{_prop};
    auto* const _ml = &_ml_real;
    size_t const _iml{};
    assert(_nrn_mechanism_get_num_vars(_prop) == 20);
 	/*initialize range parameters*/
 	a = _parm_default[0]; /* 0.02 */
 	b = _parm_default[1]; /* 0.2 */
 	c = _parm_default[2]; /* -65 */
 	d = _parm_default[3]; /* 2 */
 	f = _parm_default[4]; /* 5 */
 	g = _parm_default[5]; /* 140 */
 	Iin = _parm_default[6]; /* 10 */
 	taug = _parm_default[7]; /* 1 */
 	thresh = _parm_default[8]; /* 30 */
 	erev = _parm_default[9]; /* 0 */
 	fflag = _parm_default[10]; /* 1 */
  }
 	 assert(_nrn_mechanism_get_num_vars(_prop) == 20);
 	_nrn_mechanism_access_dparam(_prop) = _ppvar;
 	/*connect ionic variables to this model*/
 
}
 static void _initlists();
  /* some states have an absolute tolerance */
 static Symbol** _atollist;
 static HocStateTolerance _hoc_state_tol[] = {
 {0, 0}
};
 
#define _tqitem &(_ppvar[2])
 static void _net_receive(Point_process*, double*, double);
 static void _thread_mem_init(Datum*);
 static void _thread_cleanup(Datum*);
 extern Symbol* hoc_lookup(const char*);
extern void _nrn_thread_reg(int, int, void(*)(Datum*));
void _nrn_thread_table_reg(int, nrn_thread_table_check_t);
extern void hoc_register_tolerance(int, HocStateTolerance*, Symbol***);
extern void _cvode_abstol( Symbol**, double*, int);

 extern "C" void _izhi2003a_reg() {
	int _vectorized = 1;
  _initlists();
 	_pointtype = point_register_mech(_mechanism,
	 nrn_alloc,nrn_cur, nrn_jacob, nrn_state, nrn_init,
	 hoc_nrnpointerindex, 5,
	 _hoc_create_pnt, _hoc_destroy_pnt, _member_func);
  _extcall_thread.resize(4);
  _thread_mem_init(_extcall_thread.data());
 _mechtype = nrn_get_mechtype(_mechanism[1]);
 hoc_register_parm_default(_mechtype, &_parm_default);
     _nrn_setdata_reg(_mechtype, _setdata);
     _nrn_thread_reg(_mechtype, 1, _thread_mem_init);
     _nrn_thread_reg(_mechtype, 0, _thread_cleanup);
 #if NMODL_TEXT
  register_nmodl_text_and_filename(_mechtype);
#endif
   _nrn_mechanism_register_data_fields(_mechtype,
                                       _nrn_mechanism_field<double>{"a"} /* 0 */,
                                       _nrn_mechanism_field<double>{"b"} /* 1 */,
                                       _nrn_mechanism_field<double>{"c"} /* 2 */,
                                       _nrn_mechanism_field<double>{"d"} /* 3 */,
                                       _nrn_mechanism_field<double>{"f"} /* 4 */,
                                       _nrn_mechanism_field<double>{"g"} /* 5 */,
                                       _nrn_mechanism_field<double>{"Iin"} /* 6 */,
                                       _nrn_mechanism_field<double>{"taug"} /* 7 */,
                                       _nrn_mechanism_field<double>{"thresh"} /* 8 */,
                                       _nrn_mechanism_field<double>{"erev"} /* 9 */,
                                       _nrn_mechanism_field<double>{"fflag"} /* 10 */,
                                       _nrn_mechanism_field<double>{"u"} /* 11 */,
                                       _nrn_mechanism_field<double>{"V"} /* 12 */,
                                       _nrn_mechanism_field<double>{"gsyn"} /* 13 */,
                                       _nrn_mechanism_field<double>{"Du"} /* 14 */,
                                       _nrn_mechanism_field<double>{"DV"} /* 15 */,
                                       _nrn_mechanism_field<double>{"Dgsyn"} /* 16 */,
                                       _nrn_mechanism_field<double>{"v"} /* 17 */,
                                       _nrn_mechanism_field<double>{"_g"} /* 18 */,
                                       _nrn_mechanism_field<double>{"_tsav"} /* 19 */,
                                       _nrn_mechanism_field<double*>{"_nd_area", "area"} /* 0 */,
                                       _nrn_mechanism_field<Point_process*>{"_pntproc", "pntproc"} /* 1 */,
                                       _nrn_mechanism_field<void*>{"_tqitem", "netsend"} /* 2 */,
                                       _nrn_mechanism_field<void*>{"_watch_array", "watch"} /* 3 */,
                                       _nrn_mechanism_field<void*>{"_watch_array", "watch"} /* 4 */,
                                       _nrn_mechanism_field<int>{"_cvode_ieq", "cvodeieq"} /* 5 */);
  hoc_register_prop_size(_mechtype, 20, 6);
  hoc_reg_watch_allocate(_mechtype, _watch_alloc);
  hoc_register_dparam_semantics(_mechtype, 0, "area");
  hoc_register_dparam_semantics(_mechtype, 1, "pntproc");
  hoc_register_dparam_semantics(_mechtype, 2, "netsend");
  hoc_register_dparam_semantics(_mechtype, 3, "watch");
  hoc_register_dparam_semantics(_mechtype, 4, "watch");
  hoc_register_dparam_semantics(_mechtype, 5, "cvodeieq");
 	hoc_register_cvode(_mechtype, _ode_count, _ode_map, _ode_spec, _ode_matsol);
 	hoc_register_tolerance(_mechtype, _hoc_state_tol, &_atollist);
 add_nrn_has_net_event(_mechtype);
 pnt_receive[_mechtype] = _net_receive;
 pnt_receive_size[_mechtype] = 1;
 
    hoc_register_var(hoc_scdoub, hoc_vdoub, hoc_intfunc);
 	ivoc_help("help ?1 Izhi2003a /global/u2/h/hitesh/build_scratch/modfiles/izhi2003a.mod\n");
 hoc_register_limits(_mechtype, _hoc_parm_limits);
 hoc_register_units(_mechtype, _hoc_parm_units);
 }
static int _reset;
static const char *modelname = "";

static int error;
static int _ninits = 0;
static int _match_recurse=1;
static void _modl_cleanup(){ _match_recurse=1;}
static int version(_internalthreadargsproto_);
 
#define _deriv1_advance _thread[0].literal_value<int>()
#define _dith1 1
#define _recurse _thread[2].literal_value<int>()
#define _newtonspace1 _thread[3].literal_value<NewtonSpace*>()
 
static int _ode_spec1(_internalthreadargsproto_);
/*static int _ode_matsol1(_internalthreadargsproto_);*/
 static neuron::container::field_index _slist2[3];
  static neuron::container::field_index _slist1[3], _dlist1[3];
 static int states(_internalthreadargsproto_);
 
/*CVODE*/
 static int _ode_spec1 (_internalthreadargsproto_) {int _reset = 0; {
   DV = 0.04 * V * V + f * V + g - u + Iin - gsyn * ( V - erev ) ;
   Du = a * ( b * V - u ) ;
   Dgsyn = - gsyn / taug ;
   }
 return _reset;
}
 static int _ode_matsol1 (_internalthreadargsproto_) {
 DV = DV  / (1. - dt*( (( ( 0.04 )*( 1.0 ) )*( V ) + ( 0.04 * V )*( 1.0 )) + ( f )*( 1.0 ) - ( gsyn )*( ( 1.0 ) ) )) ;
 Du = Du  / (1. - dt*( ( a )*( ( ( - 1.0 ) ) ) )) ;
 Dgsyn = Dgsyn  / (1. - dt*( ( - 1.0 ) / taug )) ;
  return 0;
}
 /*END CVODE*/
 
static int states (_internalthreadargsproto_) {
  int _reset=0;
  int error = 0;
 {
  auto* _savstate1 =_thread[_dith1].get<double*>();
  auto* _dlist2 = _thread[_dith1].get<double*>() + 3;
  int _counte = -1;
 if (!_recurse) {
 _recurse = 1;
 for(int _id=0; _id < 3; _id++) {
  _savstate1[_id] = _ml->data(_iml, _slist1[_id]);
}
 error = nrn_newton_thread(_newtonspace1, 3, _slist2, neuron::scopmath::row_view{_ml, _iml}, states, _dlist2, _ml, _iml, _ppvar, _thread, _globals, _nt);
 _recurse = 0; if(error) {abort_run(error);}}
 {
   DV = 0.04 * V * V + f * V + g - u + Iin - gsyn * ( V - erev ) ;
   Du = a * ( b * V - u ) ;
   Dgsyn = - gsyn / taug ;
   {int _id; for(_id=0; _id < 3; _id++) {
if (_deriv1_advance) {
 _dlist2[++_counte] = _ml->data(_iml, _dlist1[_id]) - (_ml->data(_iml, _slist1[_id]) - _savstate1[_id])/dt;
 }else{
_dlist2[++_counte] = _ml->data(_iml, _slist1[_id]) - _savstate1[_id];}}}
 } }
 return _reset;}
 
static double _watch1_cond(Point_process* _pnt) {
   Datum* _ppvar; Datum* _thread{};
  NrnThread* _nt{static_cast<NrnThread*>(_pnt->_vnt)};
   auto* const _prop = _pnt->_prop;
  _nrn_mechanism_cache_instance _ml_real{_prop};
  auto* const _ml = &_ml_real;
  size_t _iml{};
  _ppvar = _nrn_mechanism_access_dparam(_prop);
  v = NODEV(_pnt->node);
	return  ( V ) - ( thresh ) ;
}
 
static void _net_receive (Point_process* _pnt, double* _args, double _lflag) 
{  Prop* _p; Datum* _ppvar; Datum* _thread; NrnThread* _nt;
   int _watch_rm = 0;
   _nrn_mechanism_cache_instance _ml_real{_pnt->_prop};
  auto* const _ml = &_ml_real;
  size_t const _iml{};
   _thread = nullptr; double* _globals = nullptr; _nt = (NrnThread*)_pnt->_vnt;   _ppvar = _nrn_mechanism_access_dparam(_pnt->_prop);
  if (_tsav > t){ hoc_execerror(hoc_object_name(_pnt->ob), ":Event arrived out of order. Must call ParallelContext.set_maxstep AFTER assigning minimum NetCon.delay");}
 _tsav = t;   if (_lflag == 1. ) {*(_tqitem) = nullptr;}
 {
   if ( _lflag  == 1.0 ) {
       _nrn_watch_activate(_watch_array, _watch1_cond, 1, _pnt, _watch_rm++, 2.0);
 }
   else if ( _lflag  == 2.0 ) {
     net_event ( _pnt, t ) ;
       if (nrn_netrec_state_adjust && !cvode_active_){
    /* discon state adjustment for general derivimplicit and KINETIC case */
    int __i, __neq = 3;
    double __state = V;
    double __primary_delta = (c) - __state;
    double __dtsav = dt;
    for (__i = 0; __i < __neq; ++__i) {
      _ml->data(_iml, _dlist1[__i]) = 0.0;
    }
    _ml->data(_iml, _dlist1[0]) = __primary_delta;
    dt *= 0.5;
    v = NODEV(_pnt->node);
#if NRN_VECTORIZED
    _thread = _nt->_ml_list[_mechtype]->_thread;
#endif
    _ode_matsol_instance1(_threadargs_);
    dt = __dtsav;
    for (__i = 0; __i < __neq; ++__i) {
      _ml->data(_iml, _slist1[__i]) += _ml->data(_iml, _dlist1[__i]);
    }
  } else {
 V = c ;
       }
   if (nrn_netrec_state_adjust && !cvode_active_){
    /* discon state adjustment for general derivimplicit and KINETIC case */
    int __i, __neq = 3;
    double __state = u;
    double __primary_delta = (u + d) - __state;
    double __dtsav = dt;
    for (__i = 0; __i < __neq; ++__i) {
      _ml->data(_iml, _dlist1[__i]) = 0.0;
    }
    _ml->data(_iml, _dlist1[1]) = __primary_delta;
    dt *= 0.5;
    v = NODEV(_pnt->node);
#if NRN_VECTORIZED
    _thread = _nt->_ml_list[_mechtype]->_thread;
#endif
    _ode_matsol_instance1(_threadargs_);
    dt = __dtsav;
    for (__i = 0; __i < __neq; ++__i) {
      _ml->data(_iml, _slist1[__i]) += _ml->data(_iml, _dlist1[__i]);
    }
  } else {
 u = u + d ;
       }
 }
   else {
       if (nrn_netrec_state_adjust && !cvode_active_){
    /* discon state adjustment for general derivimplicit and KINETIC case */
    int __i, __neq = 3;
    double __state = gsyn;
    double __primary_delta = (gsyn + _args[0]) - __state;
    double __dtsav = dt;
    for (__i = 0; __i < __neq; ++__i) {
      _ml->data(_iml, _dlist1[__i]) = 0.0;
    }
    _ml->data(_iml, _dlist1[2]) = __primary_delta;
    dt *= 0.5;
    v = NODEV(_pnt->node);
#if NRN_VECTORIZED
    _thread = _nt->_ml_list[_mechtype]->_thread;
#endif
    _ode_matsol_instance1(_threadargs_);
    dt = __dtsav;
    for (__i = 0; __i < __neq; ++__i) {
      _ml->data(_iml, _slist1[__i]) += _ml->data(_iml, _dlist1[__i]);
    }
  } else {
 gsyn = gsyn + _args[0] ;
       }
 }
   } }
 
static int  version ( _internalthreadargsproto_ ) {
    return 0; }
 
static double _hoc_version(void* _vptr) {
 double _r;
 Datum* _ppvar; Datum* _thread; NrnThread* _nt;
   auto* const _pnt = static_cast<Point_process*>(_vptr);
  auto* const _p = _pnt->_prop;
  if (!_p) {
    hoc_execerror("POINT_PROCESS data instance not valid", NULL);
  }
   _nrn_mechanism_cache_instance _ml_real{_p};
  auto* const _ml = &_ml_real;
  size_t const _iml{};
  _ppvar = _nrn_mechanism_access_dparam(_p);
  _thread = _extcall_thread.data();
  double* _globals = nullptr;
  if (gind != 0 && _thread != nullptr) { _globals = _thread[_gth].get<double*>(); }
  _nt = static_cast<NrnThread*>(_pnt->_vnt);
 _r = 1.;
 version ( _threadargs_ );
 return(_r);
}
 
static void _watch_alloc(Datum* _ppvar) {
  auto* _pnt = _ppvar[1].get<Point_process*>();
   _nrn_watch_allocate(_watch_array, _watch1_cond, 1, _pnt, 2.0);
 }

 
static int _ode_count(int _type){ return 3;}
 
static void _ode_spec(_nrn_model_sorted_token const& _sorted_token, NrnThread* _nt, Memb_list* _ml_arg, int _type) {
   Datum* _ppvar;
   size_t _iml;   _nrn_mechanism_cache_range* _ml;   Node* _nd{};
  double _v{};
  int _cntml;
  _nrn_mechanism_cache_range _lmr{_sorted_token, *_nt, *_ml_arg, _type};
  _ml = &_lmr;
  _cntml = _ml_arg->_nodecount;
  Datum *_thread{_ml_arg->_thread};
  double* _globals = nullptr;
  if (gind != 0 && _thread != nullptr) { _globals = _thread[_gth].get<double*>(); }
  for (_iml = 0; _iml < _cntml; ++_iml) {
    _ppvar = _ml_arg->_pdata[_iml];
    _nd = _ml_arg->_nodelist[_iml];
    v = NODEV(_nd);
     _ode_spec1 (_threadargs_);
 }}
 
static void _ode_map(Prop* _prop, int _ieq, neuron::container::data_handle<double>* _pv, neuron::container::data_handle<double>* _pvdot, double* _atol, int _type) { 
  Datum* _ppvar;
  _ppvar = _nrn_mechanism_access_dparam(_prop);
  _cvode_ieq = _ieq;
  for (int _i=0; _i < 3; ++_i) {
    _pv[_i] = _nrn_mechanism_get_param_handle(_prop, _slist1[_i]);
    _pvdot[_i] = _nrn_mechanism_get_param_handle(_prop, _dlist1[_i]);
    _cvode_abstol(_atollist, _atol, _i);
  }
 }
 
static void _ode_matsol_instance1(_internalthreadargsproto_) {
 _ode_matsol1 (_threadargs_);
 }
 
static void _ode_matsol(_nrn_model_sorted_token const& _sorted_token, NrnThread* _nt, Memb_list* _ml_arg, int _type) {
   Datum* _ppvar;
   size_t _iml;   _nrn_mechanism_cache_range* _ml;   Node* _nd{};
  double _v{};
  int _cntml;
  _nrn_mechanism_cache_range _lmr{_sorted_token, *_nt, *_ml_arg, _type};
  _ml = &_lmr;
  _cntml = _ml_arg->_nodecount;
  Datum *_thread{_ml_arg->_thread};
  double* _globals = nullptr;
  if (gind != 0 && _thread != nullptr) { _globals = _thread[_gth].get<double*>(); }
  for (_iml = 0; _iml < _cntml; ++_iml) {
    _ppvar = _ml_arg->_pdata[_iml];
    _nd = _ml_arg->_nodelist[_iml];
    v = NODEV(_nd);
 _ode_matsol_instance1(_threadargs_);
 }}
 
static void _thread_mem_init(Datum* _thread) {
   _thread[_dith1] = new double[6]{};
   _newtonspace1 = nrn_cons_newtonspace(3);
 }
 
static void _thread_cleanup(Datum* _thread) {
   delete[] _thread[_dith1].get<double*>();
   nrn_destroy_newtonspace(_newtonspace1);
 }

static void initmodel(_internalthreadargsproto_) {
  int _i; double _save;{
  V = V0;
  gsyn = gsyn0;
  u = u0;
 {
   V = - 65.0 ;
   u = 0.2 * V ;
   gsyn = 0.0 ;
   net_send ( _tqitem, nullptr, _ppvar[1].get<Point_process*>(), t +  0.0 , 1.0 ) ;
   }
 
}
}

static void nrn_init(_nrn_model_sorted_token const& _sorted_token, NrnThread* _nt, Memb_list* _ml_arg, int _type){
_nrn_mechanism_cache_range _lmr{_sorted_token, *_nt, *_ml_arg, _type};
auto* const _vec_v = _nt->node_voltage_storage();
auto* const _ml = &_lmr;
Datum* _ppvar; Datum* _thread;
Node *_nd; double _v; int* _ni; int _iml, _cntml;
_ni = _ml_arg->_nodeindices;
_cntml = _ml_arg->_nodecount;
_thread = _ml_arg->_thread;
double* _globals = nullptr;
if (gind != 0 && _thread != nullptr) { _globals = _thread[_gth].get<double*>(); }
for (_iml = 0; _iml < _cntml; ++_iml) {
 _ppvar = _ml_arg->_pdata[_iml];
 _tsav = -1e20;
   _v = _vec_v[_ni[_iml]];
 v = _v;
 initmodel(_threadargs_);
}
}

static double _nrn_current(_internalthreadargsprotocomma_ double _v) {
double _current=0.; v=_v;
{
} return _current;
}

static void nrn_cur(_nrn_model_sorted_token const& _sorted_token, NrnThread* _nt, Memb_list* _ml_arg, int _type) {
_nrn_mechanism_cache_range _lmr{_sorted_token, *_nt, *_ml_arg, _type};
auto const _vec_rhs = _nt->node_rhs_storage();
auto const _vec_sav_rhs = _nt->node_sav_rhs_storage();
auto const _vec_v = _nt->node_voltage_storage();
auto* const _ml = &_lmr;
Datum* _ppvar; Datum* _thread;
Node *_nd; int* _ni; double _rhs, _v; int _iml, _cntml;
_ni = _ml_arg->_nodeindices;
_cntml = _ml_arg->_nodecount;
_thread = _ml_arg->_thread;
double* _globals = nullptr;
if (gind != 0 && _thread != nullptr) { _globals = _thread[_gth].get<double*>(); }
for (_iml = 0; _iml < _cntml; ++_iml) {
 _ppvar = _ml_arg->_pdata[_iml];
   _v = _vec_v[_ni[_iml]];
 
}
 
}

static void nrn_jacob(_nrn_model_sorted_token const& _sorted_token, NrnThread* _nt, Memb_list* _ml_arg, int _type) {
_nrn_mechanism_cache_range _lmr{_sorted_token, *_nt, *_ml_arg, _type};
auto const _vec_d = _nt->node_d_storage();
auto const _vec_sav_d = _nt->node_sav_d_storage();
auto* const _ml = &_lmr;
Datum* _ppvar; Datum* _thread;
Node *_nd; int* _ni; int _iml, _cntml;
_ni = _ml_arg->_nodeindices;
_cntml = _ml_arg->_nodecount;
_thread = _ml_arg->_thread;
double* _globals = nullptr;
if (gind != 0 && _thread != nullptr) { _globals = _thread[_gth].get<double*>(); }
for (_iml = 0; _iml < _cntml; ++_iml) {
  _vec_d[_ni[_iml]] += _g;
 
}
 
}

static void nrn_state(_nrn_model_sorted_token const& _sorted_token, NrnThread* _nt, Memb_list* _ml_arg, int _type) {
_nrn_mechanism_cache_range _lmr{_sorted_token, *_nt, *_ml_arg, _type};
auto* const _vec_v = _nt->node_voltage_storage();
auto* const _ml = &_lmr;
Datum* _ppvar; Datum* _thread;
Node *_nd; double _v = 0.0; int* _ni;
double _dtsav = dt;
if (secondorder) { dt *= 0.5; }
_ni = _ml_arg->_nodeindices;
size_t _cntml = _ml_arg->_nodecount;
_thread = _ml_arg->_thread;
double* _globals = nullptr;
if (gind != 0 && _thread != nullptr) { _globals = _thread[_gth].get<double*>(); }
for (size_t _iml = 0; _iml < _cntml; ++_iml) {
 _ppvar = _ml_arg->_pdata[_iml];
 _nd = _ml_arg->_nodelist[_iml];
   _v = _vec_v[_ni[_iml]];
 v=_v;
{
 {  _deriv1_advance = 1;
 derivimplicit_thread(3, _slist1, _dlist1, neuron::scopmath::row_view{_ml, _iml}, states, _ml, _iml, _ppvar, _thread, _globals, _nt);
_deriv1_advance = 0;
     if (secondorder) {
    int _i;
    for (_i = 0; _i < 3; ++_i) {
      _ml->data(_iml, _slist1[_i]) += dt*_ml->data(_iml, _dlist1[_i]);
    }}
 } {
   }
}}
 dt = _dtsav;
}

static void terminal(){}

static void _initlists(){
 int _i; static int _first = 1;
  if (!_first) return;
 _slist1[0] = {V_columnindex, 0};  _dlist1[0] = {DV_columnindex, 0};
 _slist1[1] = {u_columnindex, 0};  _dlist1[1] = {Du_columnindex, 0};
 _slist1[2] = {gsyn_columnindex, 0};  _dlist1[2] = {Dgsyn_columnindex, 0};
 _slist2[0] = {V_columnindex, 0};
 _slist2[1] = {gsyn_columnindex, 0};
 _slist2[2] = {u_columnindex, 0};
_first = 0;
}

#if NMODL_TEXT
static void register_nmodl_text_and_filename(int mech_type) {
    const char* nmodl_filename = "/global/u2/h/hitesh/build_scratch/modfiles/izhi2003a.mod";
    const char* nmodl_file_text = 
  ": Izhikevich artificial neuron model from \n"
  ": EM Izhikevich \"Simple Model of Spiking Neurons\"\n"
  ": IEEE Transactions On Neural Networks, Vol. 14, No. 6, November 2003 pp 1569-1572\n"
  ": V is the voltage analog, u controls \n"
  ": see COMMENT below or izh.hoc for typical parameter values\n"
  ": uncomment lines with dvv,du to graph derivatives\n"
  "\n"
  "NEURON {\n"
  "  POINT_PROCESS Izhi2003a\n"
  "  RANGE a,b,c,d,f,g,Iin,fflag,thresh,erev,taug\n"
  "}\n"
  "\n"
  "INITIAL {\n"
  "  V=-65\n"
  "  u=0.2*V\n"
  "  gsyn=0\n"
  "  net_send(0,1)\n"
  "}\n"
  "\n"
  "PARAMETER {\n"
  "  a = 0.02\n"
  "  b = 0.2\n"
  "  c = -65\n"
  "  d = 2\n"
  "  f = 5\n"
  "  g = 140\n"
  "  Iin = 10\n"
  "  taug = 1\n"
  "  thresh=30\n"
  "  erev = 0\n"
  "  fflag = 1\n"
  "}\n"
  "\n"
  "STATE { u V gsyn } : use V for voltage so don't interfere with built-in v of cell\n"
  "\n"
  "ASSIGNED {\n"
  "}\n"
  "\n"
  "BREAKPOINT {\n"
  "  SOLVE states METHOD derivimplicit\n"
  "}\n"
  "\n"
  "DERIVATIVE states {\n"
  "  V' = 0.04*V*V + f*V + g - u + Iin - gsyn*(V-erev)\n"
  "  u' = a*(b*V-u) \n"
  "  gsyn' = -gsyn/taug\n"
  "}\n"
  "\n"
  "NET_RECEIVE (w) {\n"
  "  if (flag == 1) {\n"
  "    WATCH (V>thresh) 2\n"
  "  } else if (flag == 2) {\n"
  "    net_event(t)\n"
  "    V = c\n"
  "    u = u+d\n"
  "  } else { : synaptic activation\n"
  "    gsyn = gsyn+w\n"
  "  }\n"
  "}\n"
  "\n"
  ":** vers gives version\n"
  "PROCEDURE version () {\n"
  "\n"
  "}\n"
  "\n"
  "COMMENT\n"
  "        a        b       c      d       Iin\n"
  "================================================================================\n"
  "      0.02      0.2     -65     6      14       % tonic spiking\n"
  "      0.02      0.25    -65     6       0.5     % phasic spiking\n"
  "      0.02      0.2     -50     2      15       % tonic bursting\n"
  "      0.02      0.25    -55     0.05    0.6     % phasic bursting\n"
  "      0.02      0.2     -55     4      10       % mixed mode\n"
  "      0.01      0.2     -65     8      30       % spike frequency adaptation\n"
  "      0.02     -0.1     -55     6       0       % Class 1\n"
  "      0.2       0.26    -65     0       0       % Class 2\n"
  "      0.02      0.2     -65     6       7       % spike latency\n"
  "      0.05      0.26    -60     0       0       % subthreshold oscillations\n"
  "      0.1       0.26    -60    -1       0       % resonator\n"
  "      0.02     -0.1     -55     6       0       % integrator\n"
  "      0.03      0.25    -60     4       0       % rebound spike\n"
  "      0.03      0.25    -52     0       0       % rebound burst\n"
  "      0.03      0.25    -60     4       0       % threshold variability\n"
  "      1         1.5     -60     0     -65       % bistability\n"
  "      1         0.2     -60   -21       0       % DAP\n"
  "      0.02      1       -55     4       0       % accomodation\n"
  "     -0.02     -1       -60     8      80       % inhibition-induced spiking\n"
  "     -0.026    -1       -45     0      80       % inhibition-induced bursting    \n"
  "ENDCOMMENT\n"
  ;
    hoc_reg_nmodl_filename(mech_type, nmodl_filename);
    hoc_reg_nmodl_text(mech_type, nmodl_file_text);
}
#endif
