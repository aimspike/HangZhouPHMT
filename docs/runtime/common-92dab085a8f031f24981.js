( function () {

	// Unlike TrackballControls, it maintains the "up" direction object.up (+Y by default).
	//
	//    Orbit - left mouse / touch: one-finger move
	//    Zoom - middle mouse, or mousewheel / touch: two-finger spread or squish
	//    Pan - right mouse, or left mouse + ctrl/meta/shiftKey, or arrow keys / touch: two-finger move

	const _changeEvent = {
		type: 'change'
	};
	const _startEvent = {
		type: 'start'
	};
	const _endEvent = {
		type: 'end'
	};

	class OrbitControls extends THREE.EventDispatcher {

		constructor( object, domElement ) {

			super();
			if ( domElement === undefined ) console.warn( 'THREE.OrbitControls: The second parameter "domElement" is now mandatory.' );
			if ( domElement === document ) console.error( 'THREE.OrbitControls: "document" should not be used as the target "domElement". Please use "renderer.domElement" instead.' );
			this.object = object;
			this.domElement = domElement; // Set to false to disable this control

			this.enabled = true; // "target" sets the location of focus, where the object orbits around

			this.target = new THREE.Vector3(); // How far you can dolly in and out ( PerspectiveCamera only )

			this.minDistance = 0;
			this.maxDistance = Infinity; // How far you can zoom in and out ( OrthographicCamera only )

			this.minZoom = 0;
			this.maxZoom = Infinity; // How far you can orbit vertically, upper and lower limits.
			// Range is 0 to Math.PI radians.

			this.minPolarAngle = 0; // radians

			this.maxPolarAngle = Math.PI; // radians
			// How far you can orbit horizontally, upper and lower limits.
			// If set, the interval [ min, max ] must be a sub-interval of [ - 2 PI, 2 PI ], with ( max - min < 2 PI )

			this.minAzimuthAngle = - Infinity; // radians

			this.maxAzimuthAngle = Infinity; // radians
			// Set to true to enable damping (inertia)
			// If damping is enabled, you must call controls.update() in your animation loop

			this.enableDamping = false;
			this.dampingFactor = 0.05; // This option actually enables dollying in and out; left as "zoom" for backwards compatibility.
			// Set to false to disable zooming

			this.enableZoom = true;
			this.zoomSpeed = 1.0; // Set to false to disable rotating

			this.enableRotate = true;
			this.rotateSpeed = 1.0; // Set to false to disable panning

			this.enablePan = true;
			this.panSpeed = 1.0;
			this.screenSpacePanning = true; // if false, pan orthogonal to world-space direction camera.up

			this.keyPanSpeed = 7.0; // pixels moved per arrow key push
			// Set to true to automatically rotate around the target
			// If auto-rotate is enabled, you must call controls.update() in your animation loop

			this.autoRotate = false;
			this.autoRotateSpeed = 2.0; // 30 seconds per orbit when fps is 60
			// The four arrow keys

			this.keys = {
				LEFT: 'ArrowLeft',
				UP: 'ArrowUp',
				RIGHT: 'ArrowRight',
				BOTTOM: 'ArrowDown'
			}; // Mouse buttons

			this.mouseButtons = {
				LEFT: THREE.MOUSE.ROTATE,
				MIDDLE: THREE.MOUSE.DOLLY,
				RIGHT: THREE.MOUSE.PAN
			}; // Touch fingers

			this.touches = {
				ONE: THREE.TOUCH.ROTATE,
				TWO: THREE.TOUCH.DOLLY_PAN
			}; // for reset

			this.target0 = this.target.clone();
			this.position0 = this.object.position.clone();
			this.zoom0 = this.object.zoom; // the target DOM element for key events

			this._domElementKeyEvents = null; //
			// public methods
			//

			this.getPolarAngle = function () {

				return spherical.phi;

			};

			this.getAzimuthalAngle = function () {

				return spherical.theta;

			};

			this.listenToKeyEvents = function ( domElement ) {

				domElement.addEventListener( 'keydown', onKeyDown );
				this._domElementKeyEvents = domElement;

			};

			this.saveState = function () {

				scope.target0.copy( scope.target );
				scope.position0.copy( scope.object.position );
				scope.zoom0 = scope.object.zoom;

			};

			this.reset = function () {

				scope.target.copy( scope.target0 );
				scope.object.position.copy( scope.position0 );
				scope.object.zoom = scope.zoom0;
				scope.object.updateProjectionMatrix();
				scope.dispatchEvent( _changeEvent );
				scope.update();
				state = STATE.NONE;

			}; // this method is exposed, but perhaps it would be better if we can make it private...


			this.update = function () {

				const offset = new THREE.Vector3(); // so camera.up is the orbit axis

				const quat = new THREE.Quaternion().setFromUnitVectors( object.up, new THREE.Vector3( 0, 1, 0 ) );
				const quatInverse = quat.clone().invert();
				const lastPosition = new THREE.Vector3();
				const lastQuaternion = new THREE.Quaternion();
				const twoPI = 2 * Math.PI;
				return function update() {

					const position = scope.object.position;
					offset.copy( position ).sub( scope.target ); // rotate offset to "y-axis-is-up" space

					offset.applyQuaternion( quat ); // angle from z-axis around y-axis

					spherical.setFromVector3( offset );

					if ( scope.autoRotate && state === STATE.NONE ) {

						rotateLeft( getAutoRotationAngle() );

					}

					if ( scope.enableDamping ) {

						spherical.theta += sphericalDelta.theta * scope.dampingFactor;
						spherical.phi += sphericalDelta.phi * scope.dampingFactor;

					} else {

						spherical.theta += sphericalDelta.theta;
						spherical.phi += sphericalDelta.phi;

					} // restrict theta to be between desired limits


					let min = scope.minAzimuthAngle;
					let max = scope.maxAzimuthAngle;

					if ( isFinite( min ) && isFinite( max ) ) {

						if ( min < - Math.PI ) min += twoPI; else if ( min > Math.PI ) min -= twoPI;
						if ( max < - Math.PI ) max += twoPI; else if ( max > Math.PI ) max -= twoPI;

						if ( min <= max ) {

							spherical.theta = Math.max( min, Math.min( max, spherical.theta ) );

						} else {

							spherical.theta = spherical.theta > ( min + max ) / 2 ? Math.max( min, spherical.theta ) : Math.min( max, spherical.theta );

						}

					} // restrict phi to be between desired limits


					spherical.phi = Math.max( scope.minPolarAngle, Math.min( scope.maxPolarAngle, spherical.phi ) );
					spherical.makeSafe();
					spherical.radius *= scale; // restrict radius to be between desired limits

					spherical.radius = Math.max( scope.minDistance, Math.min( scope.maxDistance, spherical.radius ) ); // move target to panned location

					if ( scope.enableDamping === true ) {

						scope.target.addScaledVector( panOffset, scope.dampingFactor );

					} else {

						scope.target.add( panOffset );

					}

					offset.setFromSpherical( spherical ); // rotate offset back to "camera-up-vector-is-up" space

					offset.applyQuaternion( quatInverse );
					position.copy( scope.target ).add( offset );
					scope.object.lookAt( scope.target );

					if ( scope.enableDamping === true ) {

						sphericalDelta.theta *= 1 - scope.dampingFactor;
						sphericalDelta.phi *= 1 - scope.dampingFactor;
						panOffset.multiplyScalar( 1 - scope.dampingFactor );

					} else {

						sphericalDelta.set( 0, 0, 0 );
						panOffset.set( 0, 0, 0 );

					}

					scale = 1; // update condition is:
					// min(camera displacement, camera rotation in radians)^2 > EPS
					// using small-angle approximation cos(x/2) = 1 - x^2 / 8

					if ( zoomChanged || lastPosition.distanceToSquared( scope.object.position ) > EPS || 8 * ( 1 - lastQuaternion.dot( scope.object.quaternion ) ) > EPS ) {

						scope.dispatchEvent( _changeEvent );
						lastPosition.copy( scope.object.position );
						lastQuaternion.copy( scope.object.quaternion );
						zoomChanged = false;
						return true;

					}

					return false;

				};

			}();

			this.dispose = function () {

				scope.domElement.removeEventListener( 'contextmenu', onContextMenu );
				scope.domElement.removeEventListener( 'pointerdown', onPointerDown );
				scope.domElement.removeEventListener( 'wheel', onMouseWheel );
				scope.domElement.removeEventListener( 'touchstart', onTouchStart );
				scope.domElement.removeEventListener( 'touchend', onTouchEnd );
				scope.domElement.removeEventListener( 'touchmove', onTouchMove );
				scope.domElement.ownerDocument.removeEventListener( 'pointermove', onPointerMove );
				scope.domElement.ownerDocument.removeEventListener( 'pointerup', onPointerUp );

				if ( scope._domElementKeyEvents !== null ) {

					scope._domElementKeyEvents.removeEventListener( 'keydown', onKeyDown );

				} //scope.dispatchEvent( { type: 'dispose' } ); // should this be added here?

			}; //
			// internals
			//


			const scope = this;
			const STATE = {
				NONE: - 1,
				ROTATE: 0,
				DOLLY: 1,
				PAN: 2,
				TOUCH_ROTATE: 3,
				TOUCH_PAN: 4,
				TOUCH_DOLLY_PAN: 5,
				TOUCH_DOLLY_ROTATE: 6
			};
			let state = STATE.NONE;
			const EPS = 0.000001; // current position in spherical coordinates

			const spherical = new THREE.Spherical();
			const sphericalDelta = new THREE.Spherical();
			let scale = 1;
			const panOffset = new THREE.Vector3();
			let zoomChanged = false;
			const rotateStart = new THREE.Vector2();
			const rotateEnd = new THREE.Vector2();
			const rotateDelta = new THREE.Vector2();
			const panStart = new THREE.Vector2();
			const panEnd = new THREE.Vector2();
			const panDelta = new THREE.Vector2();
			const dollyStart = new THREE.Vector2();
			const dollyEnd = new THREE.Vector2();
			const dollyDelta = new THREE.Vector2();

			function getAutoRotationAngle() {

				return 2 * Math.PI / 60 / 60 * scope.autoRotateSpeed;

			}

			function getZoomScale() {

				return Math.pow( 0.95, scope.zoomSpeed );

			}

			function rotateLeft( angle ) {

				sphericalDelta.theta -= angle;

			}

			function rotateUp( angle ) {

				sphericalDelta.phi -= angle;

			}

			const panLeft = function () {

				const v = new THREE.Vector3();
				return function panLeft( distance, objectMatrix ) {

					v.setFromMatrixColumn( objectMatrix, 0 ); // get X column of objectMatrix

					v.multiplyScalar( - distance );
					panOffset.add( v );

				};

			}();

			const panUp = function () {

				const v = new THREE.Vector3();
				return function panUp( distance, objectMatrix ) {

					if ( scope.screenSpacePanning === true ) {

						v.setFromMatrixColumn( objectMatrix, 1 );

					} else {

						v.setFromMatrixColumn( objectMatrix, 0 );
						v.crossVectors( scope.object.up, v );

					}

					v.multiplyScalar( distance );
					panOffset.add( v );

				};

			}(); // deltaX and deltaY are in pixels; right and down are positive


			const pan = function () {

				const offset = new THREE.Vector3();
				return function pan( deltaX, deltaY ) {

					const element = scope.domElement;

					if ( scope.object.isPerspectiveCamera ) {

						// perspective
						const position = scope.object.position;
						offset.copy( position ).sub( scope.target );
						let targetDistance = offset.length(); // half of the fov is center to top of screen

						targetDistance *= Math.tan( scope.object.fov / 2 * Math.PI / 180.0 ); // we use only clientHeight here so aspect ratio does not distort speed

						panLeft( 2 * deltaX * targetDistance / element.clientHeight, scope.object.matrix );
						panUp( 2 * deltaY * targetDistance / element.clientHeight, scope.object.matrix );

					} else if ( scope.object.isOrthographicCamera ) {

						// orthographic
						panLeft( deltaX * ( scope.object.right - scope.object.left ) / scope.object.zoom / element.clientWidth, scope.object.matrix );
						panUp( deltaY * ( scope.object.top - scope.object.bottom ) / scope.object.zoom / element.clientHeight, scope.object.matrix );

					} else {

						// camera neither orthographic nor perspective
						console.warn( 'WARNING: OrbitControls.js encountered an unknown camera type - pan disabled.' );
						scope.enablePan = false;

					}

				};

			}();

			function dollyOut( dollyScale ) {

				if ( scope.object.isPerspectiveCamera ) {

					scale /= dollyScale;

				} else if ( scope.object.isOrthographicCamera ) {

					scope.object.zoom = Math.max( scope.minZoom, Math.min( scope.maxZoom, scope.object.zoom * dollyScale ) );
					scope.object.updateProjectionMatrix();
					zoomChanged = true;

				} else {

					console.warn( 'WARNING: OrbitControls.js encountered an unknown camera type - dolly/zoom disabled.' );
					scope.enableZoom = false;

				}

			}

			function dollyIn( dollyScale ) {

				if ( scope.object.isPerspectiveCamera ) {

					scale *= dollyScale;

				} else if ( scope.object.isOrthographicCamera ) {

					scope.object.zoom = Math.max( scope.minZoom, Math.min( scope.maxZoom, scope.object.zoom / dollyScale ) );
					scope.object.updateProjectionMatrix();
					zoomChanged = true;

				} else {

					console.warn( 'WARNING: OrbitControls.js encountered an unknown camera type - dolly/zoom disabled.' );
					scope.enableZoom = false;

				}

			} //
			// event callbacks - update the object state
			//


			function handleMouseDownRotate( event ) {

				rotateStart.set( event.clientX, event.clientY );

			}

			function handleMouseDownDolly( event ) {

				dollyStart.set( event.clientX, event.clientY );

			}

			function handleMouseDownPan( event ) {

				panStart.set( event.clientX, event.clientY );

			}

			function handleMouseMoveRotate( event ) {

				rotateEnd.set( event.clientX, event.clientY );
				rotateDelta.subVectors( rotateEnd, rotateStart ).multiplyScalar( scope.rotateSpeed );
				const element = scope.domElement;
				rotateLeft( 2 * Math.PI * rotateDelta.x / element.clientHeight ); // yes, height

				rotateUp( 2 * Math.PI * rotateDelta.y / element.clientHeight );
				rotateStart.copy( rotateEnd );
				scope.update();

			}

			function handleMouseMoveDolly( event ) {

				dollyEnd.set( event.clientX, event.clientY );
				dollyDelta.subVectors( dollyEnd, dollyStart );

				if ( dollyDelta.y > 0 ) {

					dollyOut( getZoomScale() );

				} else if ( dollyDelta.y < 0 ) {

					dollyIn( getZoomScale() );

				}

				dollyStart.copy( dollyEnd );
				scope.update();

			}

			function handleMouseMovePan( event ) {

				panEnd.set( event.clientX, event.clientY );
				panDelta.subVectors( panEnd, panStart ).multiplyScalar( scope.panSpeed );
				pan( panDelta.x, panDelta.y );
				panStart.copy( panEnd );
				scope.update();

			}

			function handleMouseUp( ) { // no-op
			}

			function handleMouseWheel( event ) {

				if ( event.deltaY < 0 ) {

					dollyIn( getZoomScale() );

				} else if ( event.deltaY > 0 ) {

					dollyOut( getZoomScale() );

				}

				scope.update();

			}

			function handleKeyDown( event ) {

				let needsUpdate = false;

				switch ( event.code ) {

					case scope.keys.UP:
						pan( 0, scope.keyPanSpeed );
						needsUpdate = true;
						break;

					case scope.keys.BOTTOM:
						pan( 0, - scope.keyPanSpeed );
						needsUpdate = true;
						break;

					case scope.keys.LEFT:
						pan( scope.keyPanSpeed, 0 );
						needsUpdate = true;
						break;

					case scope.keys.RIGHT:
						pan( - scope.keyPanSpeed, 0 );
						needsUpdate = true;
						break;

				}

				if ( needsUpdate ) {

					// prevent the browser from scrolling on cursor keys
					event.preventDefault();
					scope.update();

				}

			}

			function handleTouchStartRotate( event ) {

				if ( event.touches.length == 1 ) {

					rotateStart.set( event.touches[ 0 ].pageX, event.touches[ 0 ].pageY );

				} else {

					const x = 0.5 * ( event.touches[ 0 ].pageX + event.touches[ 1 ].pageX );
					const y = 0.5 * ( event.touches[ 0 ].pageY + event.touches[ 1 ].pageY );
					rotateStart.set( x, y );

				}

			}

			function handleTouchStartPan( event ) {

				if ( event.touches.length == 1 ) {

					panStart.set( event.touches[ 0 ].pageX, event.touches[ 0 ].pageY );

				} else {

					const x = 0.5 * ( event.touches[ 0 ].pageX + event.touches[ 1 ].pageX );
					const y = 0.5 * ( event.touches[ 0 ].pageY + event.touches[ 1 ].pageY );
					panStart.set( x, y );

				}

			}

			function handleTouchStartDolly( event ) {

				const dx = event.touches[ 0 ].pageX - event.touches[ 1 ].pageX;
				const dy = event.touches[ 0 ].pageY - event.touches[ 1 ].pageY;
				const distance = Math.sqrt( dx * dx + dy * dy );
				dollyStart.set( 0, distance );

			}

			function handleTouchStartDollyPan( event ) {

				if ( scope.enableZoom ) handleTouchStartDolly( event );
				if ( scope.enablePan ) handleTouchStartPan( event );

			}

			function handleTouchStartDollyRotate( event ) {

				if ( scope.enableZoom ) handleTouchStartDolly( event );
				if ( scope.enableRotate ) handleTouchStartRotate( event );

			}

			function handleTouchMoveRotate( event ) {

				if ( event.touches.length == 1 ) {

					rotateEnd.set( event.touches[ 0 ].pageX, event.touches[ 0 ].pageY );

				} else {

					const x = 0.5 * ( event.touches[ 0 ].pageX + event.touches[ 1 ].pageX );
					const y = 0.5 * ( event.touches[ 0 ].pageY + event.touches[ 1 ].pageY );
					rotateEnd.set( x, y );

				}

				rotateDelta.subVectors( rotateEnd, rotateStart ).multiplyScalar( scope.rotateSpeed );
				const element = scope.domElement;
				rotateLeft( 2 * Math.PI * rotateDelta.x / element.clientHeight ); // yes, height

				rotateUp( 2 * Math.PI * rotateDelta.y / element.clientHeight );
				rotateStart.copy( rotateEnd );

			}

			function handleTouchMovePan( event ) {

				if ( event.touches.length == 1 ) {

					panEnd.set( event.touches[ 0 ].pageX, event.touches[ 0 ].pageY );

				} else {

					const x = 0.5 * ( event.touches[ 0 ].pageX + event.touches[ 1 ].pageX );
					const y = 0.5 * ( event.touches[ 0 ].pageY + event.touches[ 1 ].pageY );
					panEnd.set( x, y );

				}

				panDelta.subVectors( panEnd, panStart ).multiplyScalar( scope.panSpeed );
				pan( panDelta.x, panDelta.y );
				panStart.copy( panEnd );

			}

			function handleTouchMoveDolly( event ) {

				const dx = event.touches[ 0 ].pageX - event.touches[ 1 ].pageX;
				const dy = event.touches[ 0 ].pageY - event.touches[ 1 ].pageY;
				const distance = Math.sqrt( dx * dx + dy * dy );
				dollyEnd.set( 0, distance );
				dollyDelta.set( 0, Math.pow( dollyEnd.y / dollyStart.y, scope.zoomSpeed ) );
				dollyOut( dollyDelta.y );
				dollyStart.copy( dollyEnd );

			}

			function handleTouchMoveDollyPan( event ) {

				if ( scope.enableZoom ) handleTouchMoveDolly( event );
				if ( scope.enablePan ) handleTouchMovePan( event );

			}

			function handleTouchMoveDollyRotate( event ) {

				if ( scope.enableZoom ) handleTouchMoveDolly( event );
				if ( scope.enableRotate ) handleTouchMoveRotate( event );

			}

			function handleTouchEnd( ) { // no-op
			} //
			// event handlers - FSM: listen for events and reset state
			//


			function onPointerDown( event ) {

				if ( scope.enabled === false ) return;

				switch ( event.pointerType ) {

					case 'mouse':
					case 'pen':
						onMouseDown( event );
						break;
        // TODO touch

				}

			}

			function onPointerMove( event ) {

				if ( scope.enabled === false ) return;

				switch ( event.pointerType ) {

					case 'mouse':
					case 'pen':
						onMouseMove( event );
						break;
        // TODO touch

				}

			}

			function onPointerUp( event ) {

				switch ( event.pointerType ) {

					case 'mouse':
					case 'pen':
						onMouseUp( event );
						break;
        // TODO touch

				}

			}

			function onMouseDown( event ) {

				// Prevent the browser from scrolling.
				event.preventDefault(); // Manually set the focus since calling preventDefault above
				// prevents the browser from setting it automatically.

				scope.domElement.focus ? scope.domElement.focus() : window.focus();
				let mouseAction;

				switch ( event.button ) {

					case 0:
						mouseAction = scope.mouseButtons.LEFT;
						break;

					case 1:
						mouseAction = scope.mouseButtons.MIDDLE;
						break;

					case 2:
						mouseAction = scope.mouseButtons.RIGHT;
						break;

					default:
						mouseAction = - 1;

				}

				switch ( mouseAction ) {

					case THREE.MOUSE.DOLLY:
						if ( scope.enableZoom === false ) return;
						handleMouseDownDolly( event );
						state = STATE.DOLLY;
						break;

					case THREE.MOUSE.ROTATE:
						if ( event.ctrlKey || event.metaKey || event.shiftKey ) {

							if ( scope.enablePan === false ) return;
							handleMouseDownPan( event );
							state = STATE.PAN;

						} else {

							if ( scope.enableRotate === false ) return;
							handleMouseDownRotate( event );
							state = STATE.ROTATE;

						}

						break;

					case THREE.MOUSE.PAN:
						if ( event.ctrlKey || event.metaKey || event.shiftKey ) {

							if ( scope.enableRotate === false ) return;
							handleMouseDownRotate( event );
							state = STATE.ROTATE;

						} else {

							if ( scope.enablePan === false ) return;
							handleMouseDownPan( event );
							state = STATE.PAN;

						}

						break;

					default:
						state = STATE.NONE;

				}

				if ( state !== STATE.NONE ) {

					scope.domElement.ownerDocument.addEventListener( 'pointermove', onPointerMove );
					scope.domElement.ownerDocument.addEventListener( 'pointerup', onPointerUp );
					scope.dispatchEvent( _startEvent );

				}

			}

			function onMouseMove( event ) {

				if ( scope.enabled === false ) return;
				event.preventDefault();

				switch ( state ) {

					case STATE.ROTATE:
						if ( scope.enableRotate === false ) return;
						handleMouseMoveRotate( event );
						break;

					case STATE.DOLLY:
						if ( scope.enableZoom === false ) return;
						handleMouseMoveDolly( event );
						break;

					case STATE.PAN:
						if ( scope.enablePan === false ) return;
						handleMouseMovePan( event );
						break;

				}

			}

			function onMouseUp( event ) {

				scope.domElement.ownerDocument.removeEventListener( 'pointermove', onPointerMove );
				scope.domElement.ownerDocument.removeEventListener( 'pointerup', onPointerUp );
				if ( scope.enabled === false ) return;
				handleMouseUp( event );
				scope.dispatchEvent( _endEvent );
				state = STATE.NONE;

			}

			function onMouseWheel( event ) {

				if ( scope.enabled === false || scope.enableZoom === false || state !== STATE.NONE && state !== STATE.ROTATE ) return;
				event.preventDefault();
				scope.dispatchEvent( _startEvent );
				handleMouseWheel( event );
				scope.dispatchEvent( _endEvent );

			}

			function onKeyDown( event ) {

				if ( scope.enabled === false || scope.enablePan === false ) return;
				handleKeyDown( event );

			}

			function onTouchStart( event ) {

				if ( scope.enabled === false ) return;
				event.preventDefault(); // prevent scrolling

				switch ( event.touches.length ) {

					case 1:
						switch ( scope.touches.ONE ) {

							case THREE.TOUCH.ROTATE:
								if ( scope.enableRotate === false ) return;
								handleTouchStartRotate( event );
								state = STATE.TOUCH_ROTATE;
								break;

							case THREE.TOUCH.PAN:
								if ( scope.enablePan === false ) return;
								handleTouchStartPan( event );
								state = STATE.TOUCH_PAN;
								break;

							default:
								state = STATE.NONE;

						}

						break;

					case 2:
						switch ( scope.touches.TWO ) {

							case THREE.TOUCH.DOLLY_PAN:
								if ( scope.enableZoom === false && scope.enablePan === false ) return;
								handleTouchStartDollyPan( event );
								state = STATE.TOUCH_DOLLY_PAN;
								break;

							case THREE.TOUCH.DOLLY_ROTATE:
								if ( scope.enableZoom === false && scope.enableRotate === false ) return;
								handleTouchStartDollyRotate( event );
								state = STATE.TOUCH_DOLLY_ROTATE;
								break;

							default:
								state = STATE.NONE;

						}

						break;

					default:
						state = STATE.NONE;

				}

				if ( state !== STATE.NONE ) {

					scope.dispatchEvent( _startEvent );

				}

			}

			function onTouchMove( event ) {

				if ( scope.enabled === false ) return;
				event.preventDefault(); // prevent scrolling

				switch ( state ) {

					case STATE.TOUCH_ROTATE:
						if ( scope.enableRotate === false ) return;
						handleTouchMoveRotate( event );
						scope.update();
						break;

					case STATE.TOUCH_PAN:
						if ( scope.enablePan === false ) return;
						handleTouchMovePan( event );
						scope.update();
						break;

					case STATE.TOUCH_DOLLY_PAN:
						if ( scope.enableZoom === false && scope.enablePan === false ) return;
						handleTouchMoveDollyPan( event );
						scope.update();
						break;

					case STATE.TOUCH_DOLLY_ROTATE:
						if ( scope.enableZoom === false && scope.enableRotate === false ) return;
						handleTouchMoveDollyRotate( event );
						scope.update();
						break;

					default:
						state = STATE.NONE;

				}

			}

			function onTouchEnd( event ) {

				if ( scope.enabled === false ) return;
				handleTouchEnd( event );
				scope.dispatchEvent( _endEvent );
				state = STATE.NONE;

			}

			function onContextMenu( event ) {

				if ( scope.enabled === false ) return;
				event.preventDefault();

			} //


			scope.domElement.addEventListener( 'contextmenu', onContextMenu );
			scope.domElement.addEventListener( 'pointerdown', onPointerDown );
			scope.domElement.addEventListener( 'wheel', onMouseWheel, {
				passive: false
			} );
			scope.domElement.addEventListener( 'touchstart', onTouchStart, {
				passive: false
			} );
			scope.domElement.addEventListener( 'touchend', onTouchEnd );
			scope.domElement.addEventListener( 'touchmove', onTouchMove, {
				passive: false
			} ); // force an update at start

			this.update();

		}

	} // This set of controls performs orbiting, dollying (zooming), and panning.
	// Unlike TrackballControls, it maintains the "up" direction object.up (+Y by default).
	// This is very similar to OrbitControls, another set of touch behavior
	//
	//    Orbit - right mouse, or left mouse + ctrl/meta/shiftKey / touch: two-finger rotate
	//    Zoom - middle mouse, or mousewheel / touch: two-finger spread or squish
	//    Pan - left mouse, or arrow keys / touch: one-finger move


	class MapControls extends OrbitControls {

		constructor( object, domElement ) {

			super( object, domElement );
			this.screenSpacePanning = false; // pan orthogonal to world-space direction camera.up

			this.mouseButtons.LEFT = THREE.MOUSE.PAN;
			this.mouseButtons.RIGHT = THREE.MOUSE.ROTATE;
			this.touches.ONE = THREE.TOUCH.PAN;
			this.touches.TWO = THREE.TOUCH.DOLLY_ROTATE;

		}

	}

	THREE.MapControls = MapControls;
	THREE.OrbitControls = OrbitControls;

} )();

/* ISC License. Copyright (c) Lucide Contributors.
Permission to use, copy, modify, and/or distribute this software for any purpose with or without fee is hereby granted, provided that the above copyright notice and this permission notice appear in all copies.
THE SOFTWARE IS PROVIDED "AS IS" AND THE AUTHOR DISCLAIMS ALL WARRANTIES WITH REGARD TO THIS SOFTWARE INCLUDING ALL IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS. IN NO EVENT SHALL THE AUTHOR BE LIABLE FOR ANY SPECIAL, DIRECT, INDIRECT, OR CONSEQUENTIAL DAMAGES OR ANY DAMAGES WHATSOEVER RESULTING FROM LOSS OF USE, DATA OR PROFITS, WHETHER IN AN ACTION OF CONTRACT, NEGLIGENCE OR OTHER TORTIOUS ACTION, ARISING OUT OF OR IN CONNECTION WITH THE USE OR PERFORMANCE OF THIS SOFTWARE. */
/* Lucide icon data: ISC license, Lucide Contributors. Selected icons only. */
(function(){var icons={"house":["svg",{"xmlns":"http://www.w3.org/2000/svg","width":24,"height":24,"viewBox":"0 0 24 24","fill":"none","stroke":"currentColor","stroke-width":2,"stroke-linecap":"round","stroke-linejoin":"round"},[["path",{"d":"M15 21v-8a1 1 0 0 0-1-1h-4a1 1 0 0 0-1 1v8"}],["path",{"d":"M3 10a2 2 0 0 1 .709-1.528l7-5.999a2 2 0 0 1 2.582 0l7 5.999A2 2 0 0 1 21 10v9a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"}]]],"box":["svg",{"xmlns":"http://www.w3.org/2000/svg","width":24,"height":24,"viewBox":"0 0 24 24","fill":"none","stroke":"currentColor","stroke-width":2,"stroke-linecap":"round","stroke-linejoin":"round"},[["path",{"d":"M21 8a2 2 0 0 0-1-1.73l-7-4a2 2 0 0 0-2 0l-7 4A2 2 0 0 0 3 8v8a2 2 0 0 0 1 1.73l7 4a2 2 0 0 0 2 0l7-4A2 2 0 0 0 21 16Z"}],["path",{"d":"m3.3 7 8.7 5 8.7-5"}],["path",{"d":"M12 22V12"}]]],"scan":["svg",{"xmlns":"http://www.w3.org/2000/svg","width":24,"height":24,"viewBox":"0 0 24 24","fill":"none","stroke":"currentColor","stroke-width":2,"stroke-linecap":"round","stroke-linejoin":"round"},[["path",{"d":"M3 7V5a2 2 0 0 1 2-2h2"}],["path",{"d":"M17 3h2a2 2 0 0 1 2 2v2"}],["path",{"d":"M21 17v2a2 2 0 0 1-2 2h-2"}],["path",{"d":"M7 21H5a2 2 0 0 1-2-2v-2"}]]],"footprints":["svg",{"xmlns":"http://www.w3.org/2000/svg","width":24,"height":24,"viewBox":"0 0 24 24","fill":"none","stroke":"currentColor","stroke-width":2,"stroke-linecap":"round","stroke-linejoin":"round"},[["path",{"d":"M4 16v-2.38C4 11.5 2.97 10.5 3 8c.03-2.72 1.49-6 4.5-6C9.37 2 10 3.8 10 5.5c0 3.11-2 5.66-2 8.68V16a2 2 0 1 1-4 0Z"}],["path",{"d":"M20 20v-2.38c0-2.12 1.03-3.12 1-5.62-.03-2.72-1.49-6-4.5-6C14.63 6 14 7.8 14 9.5c0 3.11 2 5.66 2 8.68V20a2 2 0 1 0 4 0Z"}],["path",{"d":"M16 17h4"}],["path",{"d":"M4 13h4"}]]],"camera":["svg",{"xmlns":"http://www.w3.org/2000/svg","width":24,"height":24,"viewBox":"0 0 24 24","fill":"none","stroke":"currentColor","stroke-width":2,"stroke-linecap":"round","stroke-linejoin":"round"},[["path",{"d":"M14.5 4h-5L7 7H4a2 2 0 0 0-2 2v9a2 2 0 0 0 2 2h16a2 2 0 0 0 2-2V9a2 2 0 0 0-2-2h-3l-2.5-3z"}],["circle",{"cx":"12","cy":"13","r":"3"}]]],"maximize":["svg",{"xmlns":"http://www.w3.org/2000/svg","width":24,"height":24,"viewBox":"0 0 24 24","fill":"none","stroke":"currentColor","stroke-width":2,"stroke-linecap":"round","stroke-linejoin":"round"},[["path",{"d":"M8 3H5a2 2 0 0 0-2 2v3"}],["path",{"d":"M21 8V5a2 2 0 0 0-2-2h-3"}],["path",{"d":"M3 16v3a2 2 0 0 0 2 2h3"}],["path",{"d":"M16 21h3a2 2 0 0 0 2-2v-3"}]]],"sliders-horizontal":["svg",{"xmlns":"http://www.w3.org/2000/svg","width":24,"height":24,"viewBox":"0 0 24 24","fill":"none","stroke":"currentColor","stroke-width":2,"stroke-linecap":"round","stroke-linejoin":"round"},[["line",{"x1":"21","x2":"14","y1":"4","y2":"4"}],["line",{"x1":"10","x2":"3","y1":"4","y2":"4"}],["line",{"x1":"21","x2":"12","y1":"12","y2":"12"}],["line",{"x1":"8","x2":"3","y1":"12","y2":"12"}],["line",{"x1":"21","x2":"16","y1":"20","y2":"20"}],["line",{"x1":"12","x2":"3","y1":"20","y2":"20"}],["line",{"x1":"14","x2":"14","y1":"2","y2":"6"}],["line",{"x1":"8","x2":"8","y1":"10","y2":"14"}],["line",{"x1":"16","x2":"16","y1":"18","y2":"22"}]]],"x":["svg",{"xmlns":"http://www.w3.org/2000/svg","width":24,"height":24,"viewBox":"0 0 24 24","fill":"none","stroke":"currentColor","stroke-width":2,"stroke-linecap":"round","stroke-linejoin":"round"},[["path",{"d":"M18 6 6 18"}],["path",{"d":"m6 6 12 12"}]]],"arrow-up":["svg",{"xmlns":"http://www.w3.org/2000/svg","width":24,"height":24,"viewBox":"0 0 24 24","fill":"none","stroke":"currentColor","stroke-width":2,"stroke-linecap":"round","stroke-linejoin":"round"},[["path",{"d":"m5 12 7-7 7 7"}],["path",{"d":"M12 19V5"}]]],"arrow-left":["svg",{"xmlns":"http://www.w3.org/2000/svg","width":24,"height":24,"viewBox":"0 0 24 24","fill":"none","stroke":"currentColor","stroke-width":2,"stroke-linecap":"round","stroke-linejoin":"round"},[["path",{"d":"m12 19-7-7 7-7"}],["path",{"d":"M19 12H5"}]]],"arrow-down":["svg",{"xmlns":"http://www.w3.org/2000/svg","width":24,"height":24,"viewBox":"0 0 24 24","fill":"none","stroke":"currentColor","stroke-width":2,"stroke-linecap":"round","stroke-linejoin":"round"},[["path",{"d":"M12 5v14"}],["path",{"d":"m19 12-7 7-7-7"}]]],"arrow-right":["svg",{"xmlns":"http://www.w3.org/2000/svg","width":24,"height":24,"viewBox":"0 0 24 24","fill":"none","stroke":"currentColor","stroke-width":2,"stroke-linecap":"round","stroke-linejoin":"round"},[["path",{"d":"M5 12h14"}],["path",{"d":"m12 5 7 7-7 7"}]]],"navigation-2":["svg",{"xmlns":"http://www.w3.org/2000/svg","width":24,"height":24,"viewBox":"0 0 24 24","fill":"none","stroke":"currentColor","stroke-width":2,"stroke-linecap":"round","stroke-linejoin":"round"},[["polygon",{"points":"12 2 19 21 12 17 5 21 12 2"}]]],"plus":["svg",{"xmlns":"http://www.w3.org/2000/svg","width":24,"height":24,"viewBox":"0 0 24 24","fill":"none","stroke":"currentColor","stroke-width":2,"stroke-linecap":"round","stroke-linejoin":"round"},[["path",{"d":"M5 12h14"}],["path",{"d":"M12 5v14"}]]],"minus":["svg",{"xmlns":"http://www.w3.org/2000/svg","width":24,"height":24,"viewBox":"0 0 24 24","fill":"none","stroke":"currentColor","stroke-width":2,"stroke-linecap":"round","stroke-linejoin":"round"},[["path",{"d":"M5 12h14"}]]],"rotate-ccw":["svg",{"xmlns":"http://www.w3.org/2000/svg","width":24,"height":24,"viewBox":"0 0 24 24","fill":"none","stroke":"currentColor","stroke-width":2,"stroke-linecap":"round","stroke-linejoin":"round"},[["path",{"d":"M3 12a9 9 0 1 0 9-9 9.75 9.75 0 0 0-6.74 2.74L3 8"}],["path",{"d":"M3 3v5h5"}]]]};function node(item){var el=document.createElementNS("http://www.w3.org/2000/svg",item[0]);Object.keys(item[1]||{}).forEach(function(key){el.setAttribute(key,item[1][key]);});(item[2]||[]).forEach(function(child){el.appendChild(node(child));});return el;}window.lucide={createIcons:function(){Array.prototype.forEach.call(document.querySelectorAll("[data-lucide]"),function(el){var name=el.getAttribute("data-lucide");if(icons[name]&&el.parentNode){var svg=node(icons[name]);svg.setAttribute("aria-hidden","true");svg.setAttribute("data-lucide",name);el.parentNode.replaceChild(svg,el);}});}};})();
( function () {

	/**
 * NVIDIA FXAA by Timothy Lottes
 * http://timothylottes.blogspot.com/2011/06/fxaa3-source-released.html
 * - WebGL port by @supereggbert
 * http://www.glge.org/demos/fxaa/
 */

	const FXAAShader = {
		uniforms: {
			'tDiffuse': {
				value: null
			},
			'resolution': {
				value: new THREE.Vector2( 1 / 1024, 1 / 512 )
			}
		},
		vertexShader:
  /* glsl */
  `

		varying vec2 vUv;

		void main() {

			vUv = uv;
			gl_Position = projectionMatrix * modelViewMatrix * vec4( position, 1.0 );

		}`,
		fragmentShader: // FXAA 3.11 implementation by NVIDIA, ported to WebGL by Agost Biro (biro@archilogic.com)
		//----------------------------------------------------------------------------------
		// File:				es3-kepler\FXAA\assets\shaders/FXAA_DefaultES.frag
		// SDK Version: v3.00
		// Email:			 gameworks@nvidia.com
		// Site:				http://developer.nvidia.com/
		//
		// Copyright (c) 2014-2015, NVIDIA CORPORATION. All rights reserved.
		//
		// Redistribution and use in source and binary forms, with or without
		// modification, are permitted provided that the following conditions
		// are met:
		//	* Redistributions of source code must retain the above copyright
		//		notice, this list of conditions and the following disclaimer.
		//	* Redistributions in binary form must reproduce the above copyright
		//		notice, this list of conditions and the following disclaimer in the
		//		documentation and/or other materials provided with the distribution.
		//	* Neither the name of NVIDIA CORPORATION nor the names of its
		//		contributors may be used to endorse or promote products derived
		//		from this software without specific prior written permission.
		//
		// THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS ``AS IS\'\' AND ANY
		// EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE
		// IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR
		// PURPOSE ARE DISCLAIMED.	IN NO EVENT SHALL THE COPYRIGHT OWNER OR
		// CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL,
		// EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO,
		// PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR
		// PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY
		// OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT
		// (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE
		// OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.
		//
		//----------------------------------------------------------------------------------

  /* glsl */
  `

		precision highp float;

		uniform sampler2D tDiffuse;

		uniform vec2 resolution;

		varying vec2 vUv;

		#define FXAA_PC 1
		#define FXAA_GLSL_100 1
		#define FXAA_QUALITY_PRESET 12

		#define FXAA_GREEN_AS_LUMA 1

		/*--------------------------------------------------------------------------*/
		#ifndef FXAA_PC_CONSOLE
				//
				// The console algorithm for PC is included
				// for developers targeting really low spec machines.
				// Likely better to just run FXAA_PC, and use a really low preset.
				//
				#define FXAA_PC_CONSOLE 0
		#endif
		/*--------------------------------------------------------------------------*/
		#ifndef FXAA_GLSL_120
				#define FXAA_GLSL_120 0
		#endif
		/*--------------------------------------------------------------------------*/
		#ifndef FXAA_GLSL_130
				#define FXAA_GLSL_130 0
		#endif
		/*--------------------------------------------------------------------------*/
		#ifndef FXAA_HLSL_3
				#define FXAA_HLSL_3 0
		#endif
		/*--------------------------------------------------------------------------*/
		#ifndef FXAA_HLSL_4
				#define FXAA_HLSL_4 0
		#endif
		/*--------------------------------------------------------------------------*/
		#ifndef FXAA_HLSL_5
				#define FXAA_HLSL_5 0
		#endif
		/*==========================================================================*/
		#ifndef FXAA_GREEN_AS_LUMA
				//
				// For those using non-linear color,
				// and either not able to get luma in alpha, or not wanting to,
				// this enables FXAA to run using green as a proxy for luma.
				// So with this enabled, no need to pack luma in alpha.
				//
				// This will turn off AA on anything which lacks some amount of green.
				// Pure red and blue or combination of only R and B, will get no AA.
				//
				// Might want to lower the settings for both,
				//		fxaaConsoleEdgeThresholdMin
				//		fxaaQualityEdgeThresholdMin
				// In order to insure AA does not get turned off on colors
				// which contain a minor amount of green.
				//
				// 1 = On.
				// 0 = Off.
				//
				#define FXAA_GREEN_AS_LUMA 0
		#endif
		/*--------------------------------------------------------------------------*/
		#ifndef FXAA_EARLY_EXIT
				//
				// Controls algorithm\'s early exit path.
				// On PS3 turning this ON adds 2 cycles to the shader.
				// On 360 turning this OFF adds 10ths of a millisecond to the shader.
				// Turning this off on console will result in a more blurry image.
				// So this defaults to on.
				//
				// 1 = On.
				// 0 = Off.
				//
				#define FXAA_EARLY_EXIT 1
		#endif
		/*--------------------------------------------------------------------------*/
		#ifndef FXAA_DISCARD
				//
				// Only valid for PC OpenGL currently.
				// Probably will not work when FXAA_GREEN_AS_LUMA = 1.
				//
				// 1 = Use discard on pixels which don\'t need AA.
				//		 For APIs which enable concurrent TEX+ROP from same surface.
				// 0 = Return unchanged color on pixels which don\'t need AA.
				//
				#define FXAA_DISCARD 0
		#endif
		/*--------------------------------------------------------------------------*/
		#ifndef FXAA_FAST_PIXEL_OFFSET
				//
				// Used for GLSL 120 only.
				//
				// 1 = GL API supports fast pixel offsets
				// 0 = do not use fast pixel offsets
				//
				#ifdef GL_EXT_gpu_shader4
						#define FXAA_FAST_PIXEL_OFFSET 1
				#endif
				#ifdef GL_NV_gpu_shader5
						#define FXAA_FAST_PIXEL_OFFSET 1
				#endif
				#ifdef GL_ARB_gpu_shader5
						#define FXAA_FAST_PIXEL_OFFSET 1
				#endif
				#ifndef FXAA_FAST_PIXEL_OFFSET
						#define FXAA_FAST_PIXEL_OFFSET 0
				#endif
		#endif
		/*--------------------------------------------------------------------------*/
		#ifndef FXAA_GATHER4_ALPHA
				//
				// 1 = API supports gather4 on alpha channel.
				// 0 = API does not support gather4 on alpha channel.
				//
				#if (FXAA_HLSL_5 == 1)
						#define FXAA_GATHER4_ALPHA 1
				#endif
				#ifdef GL_ARB_gpu_shader5
						#define FXAA_GATHER4_ALPHA 1
				#endif
				#ifdef GL_NV_gpu_shader5
						#define FXAA_GATHER4_ALPHA 1
				#endif
				#ifndef FXAA_GATHER4_ALPHA
						#define FXAA_GATHER4_ALPHA 0
				#endif
		#endif


		/*============================================================================
														FXAA QUALITY - TUNING KNOBS
		------------------------------------------------------------------------------
		NOTE the other tuning knobs are now in the shader function inputs!
		============================================================================*/
		#ifndef FXAA_QUALITY_PRESET
				//
				// Choose the quality preset.
				// This needs to be compiled into the shader as it effects code.
				// Best option to include multiple presets is to
				// in each shader define the preset, then include this file.
				//
				// OPTIONS
				// -----------------------------------------------------------------------
				// 10 to 15 - default medium dither (10=fastest, 15=highest quality)
				// 20 to 29 - less dither, more expensive (20=fastest, 29=highest quality)
				// 39			 - no dither, very expensive
				//
				// NOTES
				// -----------------------------------------------------------------------
				// 12 = slightly faster then FXAA 3.9 and higher edge quality (default)
				// 13 = about same speed as FXAA 3.9 and better than 12
				// 23 = closest to FXAA 3.9 visually and performance wise
				//	_ = the lowest digit is directly related to performance
				// _	= the highest digit is directly related to style
				//
				#define FXAA_QUALITY_PRESET 12
		#endif


		/*============================================================================

															 FXAA QUALITY - PRESETS

		============================================================================*/

		/*============================================================================
												 FXAA QUALITY - MEDIUM DITHER PRESETS
		============================================================================*/
		#if (FXAA_QUALITY_PRESET == 10)
				#define FXAA_QUALITY_PS 3
				#define FXAA_QUALITY_P0 1.5
				#define FXAA_QUALITY_P1 3.0
				#define FXAA_QUALITY_P2 12.0
		#endif
		/*--------------------------------------------------------------------------*/
		#if (FXAA_QUALITY_PRESET == 11)
				#define FXAA_QUALITY_PS 4
				#define FXAA_QUALITY_P0 1.0
				#define FXAA_QUALITY_P1 1.5
				#define FXAA_QUALITY_P2 3.0
				#define FXAA_QUALITY_P3 12.0
		#endif
		/*--------------------------------------------------------------------------*/
		#if (FXAA_QUALITY_PRESET == 12)
				#define FXAA_QUALITY_PS 5
				#define FXAA_QUALITY_P0 1.0
				#define FXAA_QUALITY_P1 1.5
				#define FXAA_QUALITY_P2 2.0
				#define FXAA_QUALITY_P3 4.0
				#define FXAA_QUALITY_P4 12.0
		#endif
		/*--------------------------------------------------------------------------*/
		#if (FXAA_QUALITY_PRESET == 13)
				#define FXAA_QUALITY_PS 6
				#define FXAA_QUALITY_P0 1.0
				#define FXAA_QUALITY_P1 1.5
				#define FXAA_QUALITY_P2 2.0
				#define FXAA_QUALITY_P3 2.0
				#define FXAA_QUALITY_P4 4.0
				#define FXAA_QUALITY_P5 12.0
		#endif
		/*--------------------------------------------------------------------------*/
		#if (FXAA_QUALITY_PRESET == 14)
				#define FXAA_QUALITY_PS 7
				#define FXAA_QUALITY_P0 1.0
				#define FXAA_QUALITY_P1 1.5
				#define FXAA_QUALITY_P2 2.0
				#define FXAA_QUALITY_P3 2.0
				#define FXAA_QUALITY_P4 2.0
				#define FXAA_QUALITY_P5 4.0
				#define FXAA_QUALITY_P6 12.0
		#endif
		/*--------------------------------------------------------------------------*/
		#if (FXAA_QUALITY_PRESET == 15)
				#define FXAA_QUALITY_PS 8
				#define FXAA_QUALITY_P0 1.0
				#define FXAA_QUALITY_P1 1.5
				#define FXAA_QUALITY_P2 2.0
				#define FXAA_QUALITY_P3 2.0
				#define FXAA_QUALITY_P4 2.0
				#define FXAA_QUALITY_P5 2.0
				#define FXAA_QUALITY_P6 4.0
				#define FXAA_QUALITY_P7 12.0
		#endif

		/*============================================================================
												 FXAA QUALITY - LOW DITHER PRESETS
		============================================================================*/
		#if (FXAA_QUALITY_PRESET == 20)
				#define FXAA_QUALITY_PS 3
				#define FXAA_QUALITY_P0 1.5
				#define FXAA_QUALITY_P1 2.0
				#define FXAA_QUALITY_P2 8.0
		#endif
		/*--------------------------------------------------------------------------*/
		#if (FXAA_QUALITY_PRESET == 21)
				#define FXAA_QUALITY_PS 4
				#define FXAA_QUALITY_P0 1.0
				#define FXAA_QUALITY_P1 1.5
				#define FXAA_QUALITY_P2 2.0
				#define FXAA_QUALITY_P3 8.0
		#endif
		/*--------------------------------------------------------------------------*/
		#if (FXAA_QUALITY_PRESET == 22)
				#define FXAA_QUALITY_PS 5
				#define FXAA_QUALITY_P0 1.0
				#define FXAA_QUALITY_P1 1.5
				#define FXAA_QUALITY_P2 2.0
				#define FXAA_QUALITY_P3 2.0
				#define FXAA_QUALITY_P4 8.0
		#endif
		/*--------------------------------------------------------------------------*/
		#if (FXAA_QUALITY_PRESET == 23)
				#define FXAA_QUALITY_PS 6
				#define FXAA_QUALITY_P0 1.0
				#define FXAA_QUALITY_P1 1.5
				#define FXAA_QUALITY_P2 2.0
				#define FXAA_QUALITY_P3 2.0
				#define FXAA_QUALITY_P4 2.0
				#define FXAA_QUALITY_P5 8.0
		#endif
		/*--------------------------------------------------------------------------*/
		#if (FXAA_QUALITY_PRESET == 24)
				#define FXAA_QUALITY_PS 7
				#define FXAA_QUALITY_P0 1.0
				#define FXAA_QUALITY_P1 1.5
				#define FXAA_QUALITY_P2 2.0
				#define FXAA_QUALITY_P3 2.0
				#define FXAA_QUALITY_P4 2.0
				#define FXAA_QUALITY_P5 3.0
				#define FXAA_QUALITY_P6 8.0
		#endif
		/*--------------------------------------------------------------------------*/
		#if (FXAA_QUALITY_PRESET == 25)
				#define FXAA_QUALITY_PS 8
				#define FXAA_QUALITY_P0 1.0
				#define FXAA_QUALITY_P1 1.5
				#define FXAA_QUALITY_P2 2.0
				#define FXAA_QUALITY_P3 2.0
				#define FXAA_QUALITY_P4 2.0
				#define FXAA_QUALITY_P5 2.0
				#define FXAA_QUALITY_P6 4.0
				#define FXAA_QUALITY_P7 8.0
		#endif
		/*--------------------------------------------------------------------------*/
		#if (FXAA_QUALITY_PRESET == 26)
				#define FXAA_QUALITY_PS 9
				#define FXAA_QUALITY_P0 1.0
				#define FXAA_QUALITY_P1 1.5
				#define FXAA_QUALITY_P2 2.0
				#define FXAA_QUALITY_P3 2.0
				#define FXAA_QUALITY_P4 2.0
				#define FXAA_QUALITY_P5 2.0
				#define FXAA_QUALITY_P6 2.0
				#define FXAA_QUALITY_P7 4.0
				#define FXAA_QUALITY_P8 8.0
		#endif
		/*--------------------------------------------------------------------------*/
		#if (FXAA_QUALITY_PRESET == 27)
				#define FXAA_QUALITY_PS 10
				#define FXAA_QUALITY_P0 1.0
				#define FXAA_QUALITY_P1 1.5
				#define FXAA_QUALITY_P2 2.0
				#define FXAA_QUALITY_P3 2.0
				#define FXAA_QUALITY_P4 2.0
				#define FXAA_QUALITY_P5 2.0
				#define FXAA_QUALITY_P6 2.0
				#define FXAA_QUALITY_P7 2.0
				#define FXAA_QUALITY_P8 4.0
				#define FXAA_QUALITY_P9 8.0
		#endif
		/*--------------------------------------------------------------------------*/
		#if (FXAA_QUALITY_PRESET == 28)
				#define FXAA_QUALITY_PS 11
				#define FXAA_QUALITY_P0 1.0
				#define FXAA_QUALITY_P1 1.5
				#define FXAA_QUALITY_P2 2.0
				#define FXAA_QUALITY_P3 2.0
				#define FXAA_QUALITY_P4 2.0
				#define FXAA_QUALITY_P5 2.0
				#define FXAA_QUALITY_P6 2.0
				#define FXAA_QUALITY_P7 2.0
				#define FXAA_QUALITY_P8 2.0
				#define FXAA_QUALITY_P9 4.0
				#define FXAA_QUALITY_P10 8.0
		#endif
		/*--------------------------------------------------------------------------*/
		#if (FXAA_QUALITY_PRESET == 29)
				#define FXAA_QUALITY_PS 12
				#define FXAA_QUALITY_P0 1.0
				#define FXAA_QUALITY_P1 1.5
				#define FXAA_QUALITY_P2 2.0
				#define FXAA_QUALITY_P3 2.0
				#define FXAA_QUALITY_P4 2.0
				#define FXAA_QUALITY_P5 2.0
				#define FXAA_QUALITY_P6 2.0
				#define FXAA_QUALITY_P7 2.0
				#define FXAA_QUALITY_P8 2.0
				#define FXAA_QUALITY_P9 2.0
				#define FXAA_QUALITY_P10 4.0
				#define FXAA_QUALITY_P11 8.0
		#endif

		/*============================================================================
												 FXAA QUALITY - EXTREME QUALITY
		============================================================================*/
		#if (FXAA_QUALITY_PRESET == 39)
				#define FXAA_QUALITY_PS 12
				#define FXAA_QUALITY_P0 1.0
				#define FXAA_QUALITY_P1 1.0
				#define FXAA_QUALITY_P2 1.0
				#define FXAA_QUALITY_P3 1.0
				#define FXAA_QUALITY_P4 1.0
				#define FXAA_QUALITY_P5 1.5
				#define FXAA_QUALITY_P6 2.0
				#define FXAA_QUALITY_P7 2.0
				#define FXAA_QUALITY_P8 2.0
				#define FXAA_QUALITY_P9 2.0
				#define FXAA_QUALITY_P10 4.0
				#define FXAA_QUALITY_P11 8.0
		#endif



		/*============================================================================

																		API PORTING

		============================================================================*/
		#if (FXAA_GLSL_100 == 1) || (FXAA_GLSL_120 == 1) || (FXAA_GLSL_130 == 1)
				#define FxaaBool bool
				#define FxaaDiscard discard
				#define FxaaFloat float
				#define FxaaFloat2 vec2
				#define FxaaFloat3 vec3
				#define FxaaFloat4 vec4
				#define FxaaHalf float
				#define FxaaHalf2 vec2
				#define FxaaHalf3 vec3
				#define FxaaHalf4 vec4
				#define FxaaInt2 ivec2
				#define FxaaSat(x) clamp(x, 0.0, 1.0)
				#define FxaaTex sampler2D
		#else
				#define FxaaBool bool
				#define FxaaDiscard clip(-1)
				#define FxaaFloat float
				#define FxaaFloat2 float2
				#define FxaaFloat3 float3
				#define FxaaFloat4 float4
				#define FxaaHalf half
				#define FxaaHalf2 half2
				#define FxaaHalf3 half3
				#define FxaaHalf4 half4
				#define FxaaSat(x) saturate(x)
		#endif
		/*--------------------------------------------------------------------------*/
		#if (FXAA_GLSL_100 == 1)
			#define FxaaTexTop(t, p) texture2D(t, p, 0.0)
			#define FxaaTexOff(t, p, o, r) texture2D(t, p + (o * r), 0.0)
		#endif
		/*--------------------------------------------------------------------------*/
		#if (FXAA_GLSL_120 == 1)
				// Requires,
				//	#version 120
				// And at least,
				//	#extension GL_EXT_gpu_shader4 : enable
				//	(or set FXAA_FAST_PIXEL_OFFSET 1 to work like DX9)
				#define FxaaTexTop(t, p) texture2DLod(t, p, 0.0)
				#if (FXAA_FAST_PIXEL_OFFSET == 1)
						#define FxaaTexOff(t, p, o, r) texture2DLodOffset(t, p, 0.0, o)
				#else
						#define FxaaTexOff(t, p, o, r) texture2DLod(t, p + (o * r), 0.0)
				#endif
				#if (FXAA_GATHER4_ALPHA == 1)
						// use #extension GL_ARB_gpu_shader5 : enable
						#define FxaaTexAlpha4(t, p) textureGather(t, p, 3)
						#define FxaaTexOffAlpha4(t, p, o) textureGatherOffset(t, p, o, 3)
						#define FxaaTexGreen4(t, p) textureGather(t, p, 1)
						#define FxaaTexOffGreen4(t, p, o) textureGatherOffset(t, p, o, 1)
				#endif
		#endif
		/*--------------------------------------------------------------------------*/
		#if (FXAA_GLSL_130 == 1)
				// Requires "#version 130" or better
				#define FxaaTexTop(t, p) textureLod(t, p, 0.0)
				#define FxaaTexOff(t, p, o, r) textureLodOffset(t, p, 0.0, o)
				#if (FXAA_GATHER4_ALPHA == 1)
						// use #extension GL_ARB_gpu_shader5 : enable
						#define FxaaTexAlpha4(t, p) textureGather(t, p, 3)
						#define FxaaTexOffAlpha4(t, p, o) textureGatherOffset(t, p, o, 3)
						#define FxaaTexGreen4(t, p) textureGather(t, p, 1)
						#define FxaaTexOffGreen4(t, p, o) textureGatherOffset(t, p, o, 1)
				#endif
		#endif
		/*--------------------------------------------------------------------------*/
		#if (FXAA_HLSL_3 == 1)
				#define FxaaInt2 float2
				#define FxaaTex sampler2D
				#define FxaaTexTop(t, p) tex2Dlod(t, float4(p, 0.0, 0.0))
				#define FxaaTexOff(t, p, o, r) tex2Dlod(t, float4(p + (o * r), 0, 0))
		#endif
		/*--------------------------------------------------------------------------*/
		#if (FXAA_HLSL_4 == 1)
				#define FxaaInt2 int2
				struct FxaaTex { SamplerState smpl; Texture2D tex; };
				#define FxaaTexTop(t, p) t.tex.SampleLevel(t.smpl, p, 0.0)
				#define FxaaTexOff(t, p, o, r) t.tex.SampleLevel(t.smpl, p, 0.0, o)
		#endif
		/*--------------------------------------------------------------------------*/
		#if (FXAA_HLSL_5 == 1)
				#define FxaaInt2 int2
				struct FxaaTex { SamplerState smpl; Texture2D tex; };
				#define FxaaTexTop(t, p) t.tex.SampleLevel(t.smpl, p, 0.0)
				#define FxaaTexOff(t, p, o, r) t.tex.SampleLevel(t.smpl, p, 0.0, o)
				#define FxaaTexAlpha4(t, p) t.tex.GatherAlpha(t.smpl, p)
				#define FxaaTexOffAlpha4(t, p, o) t.tex.GatherAlpha(t.smpl, p, o)
				#define FxaaTexGreen4(t, p) t.tex.GatherGreen(t.smpl, p)
				#define FxaaTexOffGreen4(t, p, o) t.tex.GatherGreen(t.smpl, p, o)
		#endif


		/*============================================================================
											 GREEN AS LUMA OPTION SUPPORT FUNCTION
		============================================================================*/
		#if (FXAA_GREEN_AS_LUMA == 0)
				FxaaFloat FxaaLuma(FxaaFloat4 rgba) { return rgba.w; }
		#else
				FxaaFloat FxaaLuma(FxaaFloat4 rgba) { return rgba.y; }
		#endif




		/*============================================================================

																 FXAA3 QUALITY - PC

		============================================================================*/
		#if (FXAA_PC == 1)
		/*--------------------------------------------------------------------------*/
		FxaaFloat4 FxaaPixelShader(
				//
				// Use noperspective interpolation here (turn off perspective interpolation).
				// {xy} = center of pixel
				FxaaFloat2 pos,
				//
				// Used only for FXAA Console, and not used on the 360 version.
				// Use noperspective interpolation here (turn off perspective interpolation).
				// {xy_} = upper left of pixel
				// {_zw} = lower right of pixel
				FxaaFloat4 fxaaConsolePosPos,
				//
				// Input color texture.
				// {rgb_} = color in linear or perceptual color space
				// if (FXAA_GREEN_AS_LUMA == 0)
				//		 {__a} = luma in perceptual color space (not linear)
				FxaaTex tex,
				//
				// Only used on the optimized 360 version of FXAA Console.
				// For everything but 360, just use the same input here as for "tex".
				// For 360, same texture, just alias with a 2nd sampler.
				// This sampler needs to have an exponent bias of -1.
				FxaaTex fxaaConsole360TexExpBiasNegOne,
				//
				// Only used on the optimized 360 version of FXAA Console.
				// For everything but 360, just use the same input here as for "tex".
				// For 360, same texture, just alias with a 3nd sampler.
				// This sampler needs to have an exponent bias of -2.
				FxaaTex fxaaConsole360TexExpBiasNegTwo,
				//
				// Only used on FXAA Quality.
				// This must be from a constant/uniform.
				// {x_} = 1.0/screenWidthInPixels
				// {_y} = 1.0/screenHeightInPixels
				FxaaFloat2 fxaaQualityRcpFrame,
				//
				// Only used on FXAA Console.
				// This must be from a constant/uniform.
				// This effects sub-pixel AA quality and inversely sharpness.
				//	 Where N ranges between,
				//		 N = 0.50 (default)
				//		 N = 0.33 (sharper)
				// {x__} = -N/screenWidthInPixels
				// {_y_} = -N/screenHeightInPixels
				// {_z_} =	N/screenWidthInPixels
				// {__w} =	N/screenHeightInPixels
				FxaaFloat4 fxaaConsoleRcpFrameOpt,
				//
				// Only used on FXAA Console.
				// Not used on 360, but used on PS3 and PC.
				// This must be from a constant/uniform.
				// {x__} = -2.0/screenWidthInPixels
				// {_y_} = -2.0/screenHeightInPixels
				// {_z_} =	2.0/screenWidthInPixels
				// {__w} =	2.0/screenHeightInPixels
				FxaaFloat4 fxaaConsoleRcpFrameOpt2,
				//
				// Only used on FXAA Console.
				// Only used on 360 in place of fxaaConsoleRcpFrameOpt2.
				// This must be from a constant/uniform.
				// {x__} =	8.0/screenWidthInPixels
				// {_y_} =	8.0/screenHeightInPixels
				// {_z_} = -4.0/screenWidthInPixels
				// {__w} = -4.0/screenHeightInPixels
				FxaaFloat4 fxaaConsole360RcpFrameOpt2,
				//
				// Only used on FXAA Quality.
				// This used to be the FXAA_QUALITY_SUBPIX define.
				// It is here now to allow easier tuning.
				// Choose the amount of sub-pixel aliasing removal.
				// This can effect sharpness.
				//	 1.00 - upper limit (softer)
				//	 0.75 - default amount of filtering
				//	 0.50 - lower limit (sharper, less sub-pixel aliasing removal)
				//	 0.25 - almost off
				//	 0.00 - completely off
				FxaaFloat fxaaQualitySubpix,
				//
				// Only used on FXAA Quality.
				// This used to be the FXAA_QUALITY_EDGE_THRESHOLD define.
				// It is here now to allow easier tuning.
				// The minimum amount of local contrast required to apply algorithm.
				//	 0.333 - too little (faster)
				//	 0.250 - low quality
				//	 0.166 - default
				//	 0.125 - high quality
				//	 0.063 - overkill (slower)
				FxaaFloat fxaaQualityEdgeThreshold,
				//
				// Only used on FXAA Quality.
				// This used to be the FXAA_QUALITY_EDGE_THRESHOLD_MIN define.
				// It is here now to allow easier tuning.
				// Trims the algorithm from processing darks.
				//	 0.0833 - upper limit (default, the start of visible unfiltered edges)
				//	 0.0625 - high quality (faster)
				//	 0.0312 - visible limit (slower)
				// Special notes when using FXAA_GREEN_AS_LUMA,
				//	 Likely want to set this to zero.
				//	 As colors that are mostly not-green
				//	 will appear very dark in the green channel!
				//	 Tune by looking at mostly non-green content,
				//	 then start at zero and increase until aliasing is a problem.
				FxaaFloat fxaaQualityEdgeThresholdMin,
				//
				// Only used on FXAA Console.
				// This used to be the FXAA_CONSOLE_EDGE_SHARPNESS define.
				// It is here now to allow easier tuning.
				// This does not effect PS3, as this needs to be compiled in.
				//	 Use FXAA_CONSOLE_PS3_EDGE_SHARPNESS for PS3.
				//	 Due to the PS3 being ALU bound,
				//	 there are only three safe values here: 2 and 4 and 8.
				//	 These options use the shaders ability to a free *|/ by 2|4|8.
				// For all other platforms can be a non-power of two.
				//	 8.0 is sharper (default!!!)
				//	 4.0 is softer
				//	 2.0 is really soft (good only for vector graphics inputs)
				FxaaFloat fxaaConsoleEdgeSharpness,
				//
				// Only used on FXAA Console.
				// This used to be the FXAA_CONSOLE_EDGE_THRESHOLD define.
				// It is here now to allow easier tuning.
				// This does not effect PS3, as this needs to be compiled in.
				//	 Use FXAA_CONSOLE_PS3_EDGE_THRESHOLD for PS3.
				//	 Due to the PS3 being ALU bound,
				//	 there are only two safe values here: 1/4 and 1/8.
				//	 These options use the shaders ability to a free *|/ by 2|4|8.
				// The console setting has a different mapping than the quality setting.
				// Other platforms can use other values.
				//	 0.125 leaves less aliasing, but is softer (default!!!)
				//	 0.25 leaves more aliasing, and is sharper
				FxaaFloat fxaaConsoleEdgeThreshold,
				//
				// Only used on FXAA Console.
				// This used to be the FXAA_CONSOLE_EDGE_THRESHOLD_MIN define.
				// It is here now to allow easier tuning.
				// Trims the algorithm from processing darks.
				// The console setting has a different mapping than the quality setting.
				// This only applies when FXAA_EARLY_EXIT is 1.
				// This does not apply to PS3,
				// PS3 was simplified to avoid more shader instructions.
				//	 0.06 - faster but more aliasing in darks
				//	 0.05 - default
				//	 0.04 - slower and less aliasing in darks
				// Special notes when using FXAA_GREEN_AS_LUMA,
				//	 Likely want to set this to zero.
				//	 As colors that are mostly not-green
				//	 will appear very dark in the green channel!
				//	 Tune by looking at mostly non-green content,
				//	 then start at zero and increase until aliasing is a problem.
				FxaaFloat fxaaConsoleEdgeThresholdMin,
				//
				// Extra constants for 360 FXAA Console only.
				// Use zeros or anything else for other platforms.
				// These must be in physical constant registers and NOT immediates.
				// Immediates will result in compiler un-optimizing.
				// {xyzw} = float4(1.0, -1.0, 0.25, -0.25)
				FxaaFloat4 fxaaConsole360ConstDir
		) {
		/*--------------------------------------------------------------------------*/
				FxaaFloat2 posM;
				posM.x = pos.x;
				posM.y = pos.y;
				#if (FXAA_GATHER4_ALPHA == 1)
						#if (FXAA_DISCARD == 0)
								FxaaFloat4 rgbyM = FxaaTexTop(tex, posM);
								#if (FXAA_GREEN_AS_LUMA == 0)
										#define lumaM rgbyM.w
								#else
										#define lumaM rgbyM.y
								#endif
						#endif
						#if (FXAA_GREEN_AS_LUMA == 0)
								FxaaFloat4 luma4A = FxaaTexAlpha4(tex, posM);
								FxaaFloat4 luma4B = FxaaTexOffAlpha4(tex, posM, FxaaInt2(-1, -1));
						#else
								FxaaFloat4 luma4A = FxaaTexGreen4(tex, posM);
								FxaaFloat4 luma4B = FxaaTexOffGreen4(tex, posM, FxaaInt2(-1, -1));
						#endif
						#if (FXAA_DISCARD == 1)
								#define lumaM luma4A.w
						#endif
						#define lumaE luma4A.z
						#define lumaS luma4A.x
						#define lumaSE luma4A.y
						#define lumaNW luma4B.w
						#define lumaN luma4B.z
						#define lumaW luma4B.x
				#else
						FxaaFloat4 rgbyM = FxaaTexTop(tex, posM);
						#if (FXAA_GREEN_AS_LUMA == 0)
								#define lumaM rgbyM.w
						#else
								#define lumaM rgbyM.y
						#endif
						#if (FXAA_GLSL_100 == 1)
							FxaaFloat lumaS = FxaaLuma(FxaaTexOff(tex, posM, FxaaFloat2( 0.0, 1.0), fxaaQualityRcpFrame.xy));
							FxaaFloat lumaE = FxaaLuma(FxaaTexOff(tex, posM, FxaaFloat2( 1.0, 0.0), fxaaQualityRcpFrame.xy));
							FxaaFloat lumaN = FxaaLuma(FxaaTexOff(tex, posM, FxaaFloat2( 0.0,-1.0), fxaaQualityRcpFrame.xy));
							FxaaFloat lumaW = FxaaLuma(FxaaTexOff(tex, posM, FxaaFloat2(-1.0, 0.0), fxaaQualityRcpFrame.xy));
						#else
							FxaaFloat lumaS = FxaaLuma(FxaaTexOff(tex, posM, FxaaInt2( 0, 1), fxaaQualityRcpFrame.xy));
							FxaaFloat lumaE = FxaaLuma(FxaaTexOff(tex, posM, FxaaInt2( 1, 0), fxaaQualityRcpFrame.xy));
							FxaaFloat lumaN = FxaaLuma(FxaaTexOff(tex, posM, FxaaInt2( 0,-1), fxaaQualityRcpFrame.xy));
							FxaaFloat lumaW = FxaaLuma(FxaaTexOff(tex, posM, FxaaInt2(-1, 0), fxaaQualityRcpFrame.xy));
						#endif
				#endif
		/*--------------------------------------------------------------------------*/
				FxaaFloat maxSM = max(lumaS, lumaM);
				FxaaFloat minSM = min(lumaS, lumaM);
				FxaaFloat maxESM = max(lumaE, maxSM);
				FxaaFloat minESM = min(lumaE, minSM);
				FxaaFloat maxWN = max(lumaN, lumaW);
				FxaaFloat minWN = min(lumaN, lumaW);
				FxaaFloat rangeMax = max(maxWN, maxESM);
				FxaaFloat rangeMin = min(minWN, minESM);
				FxaaFloat rangeMaxScaled = rangeMax * fxaaQualityEdgeThreshold;
				FxaaFloat range = rangeMax - rangeMin;
				FxaaFloat rangeMaxClamped = max(fxaaQualityEdgeThresholdMin, rangeMaxScaled);
				FxaaBool earlyExit = range < rangeMaxClamped;
		/*--------------------------------------------------------------------------*/
				if(earlyExit)
						#if (FXAA_DISCARD == 1)
								FxaaDiscard;
						#else
								return rgbyM;
						#endif
		/*--------------------------------------------------------------------------*/
				#if (FXAA_GATHER4_ALPHA == 0)
						#if (FXAA_GLSL_100 == 1)
							FxaaFloat lumaNW = FxaaLuma(FxaaTexOff(tex, posM, FxaaFloat2(-1.0,-1.0), fxaaQualityRcpFrame.xy));
							FxaaFloat lumaSE = FxaaLuma(FxaaTexOff(tex, posM, FxaaFloat2( 1.0, 1.0), fxaaQualityRcpFrame.xy));
							FxaaFloat lumaNE = FxaaLuma(FxaaTexOff(tex, posM, FxaaFloat2( 1.0,-1.0), fxaaQualityRcpFrame.xy));
							FxaaFloat lumaSW = FxaaLuma(FxaaTexOff(tex, posM, FxaaFloat2(-1.0, 1.0), fxaaQualityRcpFrame.xy));
						#else
							FxaaFloat lumaNW = FxaaLuma(FxaaTexOff(tex, posM, FxaaInt2(-1,-1), fxaaQualityRcpFrame.xy));
							FxaaFloat lumaSE = FxaaLuma(FxaaTexOff(tex, posM, FxaaInt2( 1, 1), fxaaQualityRcpFrame.xy));
							FxaaFloat lumaNE = FxaaLuma(FxaaTexOff(tex, posM, FxaaInt2( 1,-1), fxaaQualityRcpFrame.xy));
							FxaaFloat lumaSW = FxaaLuma(FxaaTexOff(tex, posM, FxaaInt2(-1, 1), fxaaQualityRcpFrame.xy));
						#endif
				#else
						FxaaFloat lumaNE = FxaaLuma(FxaaTexOff(tex, posM, FxaaInt2(1, -1), fxaaQualityRcpFrame.xy));
						FxaaFloat lumaSW = FxaaLuma(FxaaTexOff(tex, posM, FxaaInt2(-1, 1), fxaaQualityRcpFrame.xy));
				#endif
		/*--------------------------------------------------------------------------*/
				FxaaFloat lumaNS = lumaN + lumaS;
				FxaaFloat lumaWE = lumaW + lumaE;
				FxaaFloat subpixRcpRange = 1.0/range;
				FxaaFloat subpixNSWE = lumaNS + lumaWE;
				FxaaFloat edgeHorz1 = (-2.0 * lumaM) + lumaNS;
				FxaaFloat edgeVert1 = (-2.0 * lumaM) + lumaWE;
		/*--------------------------------------------------------------------------*/
				FxaaFloat lumaNESE = lumaNE + lumaSE;
				FxaaFloat lumaNWNE = lumaNW + lumaNE;
				FxaaFloat edgeHorz2 = (-2.0 * lumaE) + lumaNESE;
				FxaaFloat edgeVert2 = (-2.0 * lumaN) + lumaNWNE;
		/*--------------------------------------------------------------------------*/
				FxaaFloat lumaNWSW = lumaNW + lumaSW;
				FxaaFloat lumaSWSE = lumaSW + lumaSE;
				FxaaFloat edgeHorz4 = (abs(edgeHorz1) * 2.0) + abs(edgeHorz2);
				FxaaFloat edgeVert4 = (abs(edgeVert1) * 2.0) + abs(edgeVert2);
				FxaaFloat edgeHorz3 = (-2.0 * lumaW) + lumaNWSW;
				FxaaFloat edgeVert3 = (-2.0 * lumaS) + lumaSWSE;
				FxaaFloat edgeHorz = abs(edgeHorz3) + edgeHorz4;
				FxaaFloat edgeVert = abs(edgeVert3) + edgeVert4;
		/*--------------------------------------------------------------------------*/
				FxaaFloat subpixNWSWNESE = lumaNWSW + lumaNESE;
				FxaaFloat lengthSign = fxaaQualityRcpFrame.x;
				FxaaBool horzSpan = edgeHorz >= edgeVert;
				FxaaFloat subpixA = subpixNSWE * 2.0 + subpixNWSWNESE;
		/*--------------------------------------------------------------------------*/
				if(!horzSpan) lumaN = lumaW;
				if(!horzSpan) lumaS = lumaE;
				if(horzSpan) lengthSign = fxaaQualityRcpFrame.y;
				FxaaFloat subpixB = (subpixA * (1.0/12.0)) - lumaM;
		/*--------------------------------------------------------------------------*/
				FxaaFloat gradientN = lumaN - lumaM;
				FxaaFloat gradientS = lumaS - lumaM;
				FxaaFloat lumaNN = lumaN + lumaM;
				FxaaFloat lumaSS = lumaS + lumaM;
				FxaaBool pairN = abs(gradientN) >= abs(gradientS);
				FxaaFloat gradient = max(abs(gradientN), abs(gradientS));
				if(pairN) lengthSign = -lengthSign;
				FxaaFloat subpixC = FxaaSat(abs(subpixB) * subpixRcpRange);
		/*--------------------------------------------------------------------------*/
				FxaaFloat2 posB;
				posB.x = posM.x;
				posB.y = posM.y;
				FxaaFloat2 offNP;
				offNP.x = (!horzSpan) ? 0.0 : fxaaQualityRcpFrame.x;
				offNP.y = ( horzSpan) ? 0.0 : fxaaQualityRcpFrame.y;
				if(!horzSpan) posB.x += lengthSign * 0.5;
				if( horzSpan) posB.y += lengthSign * 0.5;
		/*--------------------------------------------------------------------------*/
				FxaaFloat2 posN;
				posN.x = posB.x - offNP.x * FXAA_QUALITY_P0;
				posN.y = posB.y - offNP.y * FXAA_QUALITY_P0;
				FxaaFloat2 posP;
				posP.x = posB.x + offNP.x * FXAA_QUALITY_P0;
				posP.y = posB.y + offNP.y * FXAA_QUALITY_P0;
				FxaaFloat subpixD = ((-2.0)*subpixC) + 3.0;
				FxaaFloat lumaEndN = FxaaLuma(FxaaTexTop(tex, posN));
				FxaaFloat subpixE = subpixC * subpixC;
				FxaaFloat lumaEndP = FxaaLuma(FxaaTexTop(tex, posP));
		/*--------------------------------------------------------------------------*/
				if(!pairN) lumaNN = lumaSS;
				FxaaFloat gradientScaled = gradient * 1.0/4.0;
				FxaaFloat lumaMM = lumaM - lumaNN * 0.5;
				FxaaFloat subpixF = subpixD * subpixE;
				FxaaBool lumaMLTZero = lumaMM < 0.0;
		/*--------------------------------------------------------------------------*/
				lumaEndN -= lumaNN * 0.5;
				lumaEndP -= lumaNN * 0.5;
				FxaaBool doneN = abs(lumaEndN) >= gradientScaled;
				FxaaBool doneP = abs(lumaEndP) >= gradientScaled;
				if(!doneN) posN.x -= offNP.x * FXAA_QUALITY_P1;
				if(!doneN) posN.y -= offNP.y * FXAA_QUALITY_P1;
				FxaaBool doneNP = (!doneN) || (!doneP);
				if(!doneP) posP.x += offNP.x * FXAA_QUALITY_P1;
				if(!doneP) posP.y += offNP.y * FXAA_QUALITY_P1;
		/*--------------------------------------------------------------------------*/
				if(doneNP) {
						if(!doneN) lumaEndN = FxaaLuma(FxaaTexTop(tex, posN.xy));
						if(!doneP) lumaEndP = FxaaLuma(FxaaTexTop(tex, posP.xy));
						if(!doneN) lumaEndN = lumaEndN - lumaNN * 0.5;
						if(!doneP) lumaEndP = lumaEndP - lumaNN * 0.5;
						doneN = abs(lumaEndN) >= gradientScaled;
						doneP = abs(lumaEndP) >= gradientScaled;
						if(!doneN) posN.x -= offNP.x * FXAA_QUALITY_P2;
						if(!doneN) posN.y -= offNP.y * FXAA_QUALITY_P2;
						doneNP = (!doneN) || (!doneP);
						if(!doneP) posP.x += offNP.x * FXAA_QUALITY_P2;
						if(!doneP) posP.y += offNP.y * FXAA_QUALITY_P2;
		/*--------------------------------------------------------------------------*/
						#if (FXAA_QUALITY_PS > 3)
						if(doneNP) {
								if(!doneN) lumaEndN = FxaaLuma(FxaaTexTop(tex, posN.xy));
								if(!doneP) lumaEndP = FxaaLuma(FxaaTexTop(tex, posP.xy));
								if(!doneN) lumaEndN = lumaEndN - lumaNN * 0.5;
								if(!doneP) lumaEndP = lumaEndP - lumaNN * 0.5;
								doneN = abs(lumaEndN) >= gradientScaled;
								doneP = abs(lumaEndP) >= gradientScaled;
								if(!doneN) posN.x -= offNP.x * FXAA_QUALITY_P3;
								if(!doneN) posN.y -= offNP.y * FXAA_QUALITY_P3;
								doneNP = (!doneN) || (!doneP);
								if(!doneP) posP.x += offNP.x * FXAA_QUALITY_P3;
								if(!doneP) posP.y += offNP.y * FXAA_QUALITY_P3;
		/*--------------------------------------------------------------------------*/
								#if (FXAA_QUALITY_PS > 4)
								if(doneNP) {
										if(!doneN) lumaEndN = FxaaLuma(FxaaTexTop(tex, posN.xy));
										if(!doneP) lumaEndP = FxaaLuma(FxaaTexTop(tex, posP.xy));
										if(!doneN) lumaEndN = lumaEndN - lumaNN * 0.5;
										if(!doneP) lumaEndP = lumaEndP - lumaNN * 0.5;
										doneN = abs(lumaEndN) >= gradientScaled;
										doneP = abs(lumaEndP) >= gradientScaled;
										if(!doneN) posN.x -= offNP.x * FXAA_QUALITY_P4;
										if(!doneN) posN.y -= offNP.y * FXAA_QUALITY_P4;
										doneNP = (!doneN) || (!doneP);
										if(!doneP) posP.x += offNP.x * FXAA_QUALITY_P4;
										if(!doneP) posP.y += offNP.y * FXAA_QUALITY_P4;
		/*--------------------------------------------------------------------------*/
										#if (FXAA_QUALITY_PS > 5)
										if(doneNP) {
												if(!doneN) lumaEndN = FxaaLuma(FxaaTexTop(tex, posN.xy));
												if(!doneP) lumaEndP = FxaaLuma(FxaaTexTop(tex, posP.xy));
												if(!doneN) lumaEndN = lumaEndN - lumaNN * 0.5;
												if(!doneP) lumaEndP = lumaEndP - lumaNN * 0.5;
												doneN = abs(lumaEndN) >= gradientScaled;
												doneP = abs(lumaEndP) >= gradientScaled;
												if(!doneN) posN.x -= offNP.x * FXAA_QUALITY_P5;
												if(!doneN) posN.y -= offNP.y * FXAA_QUALITY_P5;
												doneNP = (!doneN) || (!doneP);
												if(!doneP) posP.x += offNP.x * FXAA_QUALITY_P5;
												if(!doneP) posP.y += offNP.y * FXAA_QUALITY_P5;
		/*--------------------------------------------------------------------------*/
												#if (FXAA_QUALITY_PS > 6)
												if(doneNP) {
														if(!doneN) lumaEndN = FxaaLuma(FxaaTexTop(tex, posN.xy));
														if(!doneP) lumaEndP = FxaaLuma(FxaaTexTop(tex, posP.xy));
														if(!doneN) lumaEndN = lumaEndN - lumaNN * 0.5;
														if(!doneP) lumaEndP = lumaEndP - lumaNN * 0.5;
														doneN = abs(lumaEndN) >= gradientScaled;
														doneP = abs(lumaEndP) >= gradientScaled;
														if(!doneN) posN.x -= offNP.x * FXAA_QUALITY_P6;
														if(!doneN) posN.y -= offNP.y * FXAA_QUALITY_P6;
														doneNP = (!doneN) || (!doneP);
														if(!doneP) posP.x += offNP.x * FXAA_QUALITY_P6;
														if(!doneP) posP.y += offNP.y * FXAA_QUALITY_P6;
		/*--------------------------------------------------------------------------*/
														#if (FXAA_QUALITY_PS > 7)
														if(doneNP) {
																if(!doneN) lumaEndN = FxaaLuma(FxaaTexTop(tex, posN.xy));
																if(!doneP) lumaEndP = FxaaLuma(FxaaTexTop(tex, posP.xy));
																if(!doneN) lumaEndN = lumaEndN - lumaNN * 0.5;
																if(!doneP) lumaEndP = lumaEndP - lumaNN * 0.5;
																doneN = abs(lumaEndN) >= gradientScaled;
																doneP = abs(lumaEndP) >= gradientScaled;
																if(!doneN) posN.x -= offNP.x * FXAA_QUALITY_P7;
																if(!doneN) posN.y -= offNP.y * FXAA_QUALITY_P7;
																doneNP = (!doneN) || (!doneP);
																if(!doneP) posP.x += offNP.x * FXAA_QUALITY_P7;
																if(!doneP) posP.y += offNP.y * FXAA_QUALITY_P7;
		/*--------------------------------------------------------------------------*/
				#if (FXAA_QUALITY_PS > 8)
				if(doneNP) {
						if(!doneN) lumaEndN = FxaaLuma(FxaaTexTop(tex, posN.xy));
						if(!doneP) lumaEndP = FxaaLuma(FxaaTexTop(tex, posP.xy));
						if(!doneN) lumaEndN = lumaEndN - lumaNN * 0.5;
						if(!doneP) lumaEndP = lumaEndP - lumaNN * 0.5;
						doneN = abs(lumaEndN) >= gradientScaled;
						doneP = abs(lumaEndP) >= gradientScaled;
						if(!doneN) posN.x -= offNP.x * FXAA_QUALITY_P8;
						if(!doneN) posN.y -= offNP.y * FXAA_QUALITY_P8;
						doneNP = (!doneN) || (!doneP);
						if(!doneP) posP.x += offNP.x * FXAA_QUALITY_P8;
						if(!doneP) posP.y += offNP.y * FXAA_QUALITY_P8;
		/*--------------------------------------------------------------------------*/
						#if (FXAA_QUALITY_PS > 9)
						if(doneNP) {
								if(!doneN) lumaEndN = FxaaLuma(FxaaTexTop(tex, posN.xy));
								if(!doneP) lumaEndP = FxaaLuma(FxaaTexTop(tex, posP.xy));
								if(!doneN) lumaEndN = lumaEndN - lumaNN * 0.5;
								if(!doneP) lumaEndP = lumaEndP - lumaNN * 0.5;
								doneN = abs(lumaEndN) >= gradientScaled;
								doneP = abs(lumaEndP) >= gradientScaled;
								if(!doneN) posN.x -= offNP.x * FXAA_QUALITY_P9;
								if(!doneN) posN.y -= offNP.y * FXAA_QUALITY_P9;
								doneNP = (!doneN) || (!doneP);
								if(!doneP) posP.x += offNP.x * FXAA_QUALITY_P9;
								if(!doneP) posP.y += offNP.y * FXAA_QUALITY_P9;
		/*--------------------------------------------------------------------------*/
								#if (FXAA_QUALITY_PS > 10)
								if(doneNP) {
										if(!doneN) lumaEndN = FxaaLuma(FxaaTexTop(tex, posN.xy));
										if(!doneP) lumaEndP = FxaaLuma(FxaaTexTop(tex, posP.xy));
										if(!doneN) lumaEndN = lumaEndN - lumaNN * 0.5;
										if(!doneP) lumaEndP = lumaEndP - lumaNN * 0.5;
										doneN = abs(lumaEndN) >= gradientScaled;
										doneP = abs(lumaEndP) >= gradientScaled;
										if(!doneN) posN.x -= offNP.x * FXAA_QUALITY_P10;
										if(!doneN) posN.y -= offNP.y * FXAA_QUALITY_P10;
										doneNP = (!doneN) || (!doneP);
										if(!doneP) posP.x += offNP.x * FXAA_QUALITY_P10;
										if(!doneP) posP.y += offNP.y * FXAA_QUALITY_P10;
		/*--------------------------------------------------------------------------*/
										#if (FXAA_QUALITY_PS > 11)
										if(doneNP) {
												if(!doneN) lumaEndN = FxaaLuma(FxaaTexTop(tex, posN.xy));
												if(!doneP) lumaEndP = FxaaLuma(FxaaTexTop(tex, posP.xy));
												if(!doneN) lumaEndN = lumaEndN - lumaNN * 0.5;
												if(!doneP) lumaEndP = lumaEndP - lumaNN * 0.5;
												doneN = abs(lumaEndN) >= gradientScaled;
												doneP = abs(lumaEndP) >= gradientScaled;
												if(!doneN) posN.x -= offNP.x * FXAA_QUALITY_P11;
												if(!doneN) posN.y -= offNP.y * FXAA_QUALITY_P11;
												doneNP = (!doneN) || (!doneP);
												if(!doneP) posP.x += offNP.x * FXAA_QUALITY_P11;
												if(!doneP) posP.y += offNP.y * FXAA_QUALITY_P11;
		/*--------------------------------------------------------------------------*/
												#if (FXAA_QUALITY_PS > 12)
												if(doneNP) {
														if(!doneN) lumaEndN = FxaaLuma(FxaaTexTop(tex, posN.xy));
														if(!doneP) lumaEndP = FxaaLuma(FxaaTexTop(tex, posP.xy));
														if(!doneN) lumaEndN = lumaEndN - lumaNN * 0.5;
														if(!doneP) lumaEndP = lumaEndP - lumaNN * 0.5;
														doneN = abs(lumaEndN) >= gradientScaled;
														doneP = abs(lumaEndP) >= gradientScaled;
														if(!doneN) posN.x -= offNP.x * FXAA_QUALITY_P12;
														if(!doneN) posN.y -= offNP.y * FXAA_QUALITY_P12;
														doneNP = (!doneN) || (!doneP);
														if(!doneP) posP.x += offNP.x * FXAA_QUALITY_P12;
														if(!doneP) posP.y += offNP.y * FXAA_QUALITY_P12;
		/*--------------------------------------------------------------------------*/
												}
												#endif
		/*--------------------------------------------------------------------------*/
										}
										#endif
		/*--------------------------------------------------------------------------*/
								}
								#endif
		/*--------------------------------------------------------------------------*/
						}
						#endif
		/*--------------------------------------------------------------------------*/
				}
				#endif
		/*--------------------------------------------------------------------------*/
														}
														#endif
		/*--------------------------------------------------------------------------*/
												}
												#endif
		/*--------------------------------------------------------------------------*/
										}
										#endif
		/*--------------------------------------------------------------------------*/
								}
								#endif
		/*--------------------------------------------------------------------------*/
						}
						#endif
		/*--------------------------------------------------------------------------*/
				}
		/*--------------------------------------------------------------------------*/
				FxaaFloat dstN = posM.x - posN.x;
				FxaaFloat dstP = posP.x - posM.x;
				if(!horzSpan) dstN = posM.y - posN.y;
				if(!horzSpan) dstP = posP.y - posM.y;
		/*--------------------------------------------------------------------------*/
				FxaaBool goodSpanN = (lumaEndN < 0.0) != lumaMLTZero;
				FxaaFloat spanLength = (dstP + dstN);
				FxaaBool goodSpanP = (lumaEndP < 0.0) != lumaMLTZero;
				FxaaFloat spanLengthRcp = 1.0/spanLength;
		/*--------------------------------------------------------------------------*/
				FxaaBool directionN = dstN < dstP;
				FxaaFloat dst = min(dstN, dstP);
				FxaaBool goodSpan = directionN ? goodSpanN : goodSpanP;
				FxaaFloat subpixG = subpixF * subpixF;
				FxaaFloat pixelOffset = (dst * (-spanLengthRcp)) + 0.5;
				FxaaFloat subpixH = subpixG * fxaaQualitySubpix;
		/*--------------------------------------------------------------------------*/
				FxaaFloat pixelOffsetGood = goodSpan ? pixelOffset : 0.0;
				FxaaFloat pixelOffsetSubpix = max(pixelOffsetGood, subpixH);
				if(!horzSpan) posM.x += pixelOffsetSubpix * lengthSign;
				if( horzSpan) posM.y += pixelOffsetSubpix * lengthSign;
				#if (FXAA_DISCARD == 1)
						return FxaaTexTop(tex, posM);
				#else
						return FxaaFloat4(FxaaTexTop(tex, posM).xyz, lumaM);
				#endif
		}
		/*==========================================================================*/
		#endif

		void main() {
			gl_FragColor = FxaaPixelShader(
				vUv,
				vec4(0.0),
				tDiffuse,
				tDiffuse,
				tDiffuse,
				resolution,
				vec4(0.0),
				vec4(0.0),
				vec4(0.0),
				0.75,
				0.166,
				0.0833,
				0.0,
				0.0,
				0.0,
				vec4(0.0)
			);

			// TODO avoid querying texture twice for same texel
			gl_FragColor.a = texture2D(tDiffuse, vUv).a;
		}`
	};

	THREE.FXAAShader = FXAAShader;

} )();

// Read the suspended settings with the same validation in the loader and UI.
// This does not refresh credentials, write storage or make cloud requests.
function readHouseSettingsCache(){
 const prefix=window.HOUSE_STORAGE_PREFIX||'house89a.settings.v1.';let localAvailable=true;
 const read=key=>{let value;try{value=localStorage.getItem(prefix+key)}catch{localAvailable=false;return null}try{return JSON.parse(value||'null')}catch{return null}};
 const usable=r=>r?.payload?.schema===1&&r.payload.finishes&&typeof r.payload.finishes==='object'&&Array.isArray(r.payload.doors)&&r.payload.controls&&typeof r.payload.controls==='object'&&JSON.stringify(r.payload).length<64000&&Number.isSafeInteger(r.revision)&&r.revision>=0;
 let record=read('guest'),source='defaults';if(usable(record))source='guest';else record=null;
 try{const config=validateHouseCloudConfig(window.HOUSE_CLOUD_CONFIG)||validateHouseCloudConfig(read('config')),session=read('session');if(config&&session?.project===config.url&&typeof session.user?.id==='string'){const account=read(config.url+'|'+session.user.id);if(usable(account)){record=account;source='account';}}}catch{}
 return {record,source,localAvailable};
}
function readHouseInitialDecor(family='a'){
 const explicit=new URLSearchParams(location.search).get('decor');if(['a','bare'].includes(explicit))return explicit;
 // The entry always presents furnished A unless its link explicitly selects
 // bare. Suspended historical records remain intact and otherwise read-only.
 return 'a';
}
function validateHouseCloudConfig(candidate){
 if(!candidate?.url||!candidate?.publishableKey)return null;
 const url=new URL(candidate.url);if(url.protocol!=='https:'||url.username||url.password||url.search||url.hash||!['','/'].includes(url.pathname))throw Error('项目地址应为不带路径的 HTTPS URL。');
 const key=String(candidate.publishableKey).trim();let allowed=/^sb_publishable_[A-Za-z0-9_-]+$/.test(key);
 if(!allowed){try{const body=JSON.parse(atob(key.split('.')[1].replace(/-/g,'+').replace(/_/g,'/')));allowed=body.role==='anon';}catch{}}
 if(!allowed)throw Error('仅接受公开 publishable / anon key，不能使用服务端密钥。');
 return {url:url.origin,publishableKey:key};
}
// Optional account sync uses Supabase HTTPS REST; the offline HTML has no SDK dependency.
function createHouseSettingsStorage(options){
 const $=id=>document.getElementById(id),prefix=window.HOUSE_STORAGE_PREFIX||'house89a.settings.v1.',defaults=options.read(),preview=!!options.preview;
 let applying=false,record=null,session=null,config=null,account='guest',timer=null,cloudTimer=null,busy=false,conflict=null,ready=false,localAvailable=true,epoch=0;
 const copy=v=>JSON.parse(JSON.stringify(v)),same=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
 function readLocal(key){let text;try{text=localStorage.getItem(prefix+key);}catch{localAvailable=false;return null;}try{return JSON.parse(text||'null');}catch{return null;}}
 function writeLocal(key,value){if(preview)return true;try{localStorage.setItem(prefix+key,JSON.stringify(value));return true;}catch{localAvailable=false;return false;}}
 function removeLocal(key){if(preview)return;try{localStorage.removeItem(prefix+key);}catch{}}
 function keyFor(){return account==='guest'?'guest':config.url+'|'+account;}
 function status(text,error=false){$('cloudStatus').textContent=text;$('cloudStatus').classList.toggle('cloud-warning',error);}
 function localStatus(){$('localSaveStatus').textContent=preview?'检测模式：临时调整不会保存。':localAvailable?'设置已自动保存在此浏览器。':'此浏览器无法持久保存，请导出设置备份。';}
 function persist(){writeLocal(keyFor(),record);localStatus();}
 function restore(payload){applying=true;try{options.restore(copy(payload));}finally{applying=false;}}
 function validPayload(payload){return payload&&payload.schema===1&&payload.finishes&&typeof payload.finishes==='object'&&Array.isArray(payload.doors)&&payload.controls&&typeof payload.controls==='object'&&JSON.stringify(payload).length<64000;}
 function loadRecord(key,fallback){const r=readLocal(key);return r&&validPayload(r.payload)&&Number.isSafeInteger(r.revision)&&r.revision>=0?{...r,pending:!!r.pending}:{payload:copy(fallback),pending:false,revision:0};}
 // T06: suspend the feature before binding UI, persistence or network events.
 // Read existing settings once; never refresh a session or alter stored data.
 if(options.enabled===false){
  const {record:cachedRecord,source,localAvailable:available}=readHouseSettingsCache();localAvailable=available;
  restore(cachedRecord?.payload||defaults);
  return {get diagnostics(){return {enabled:false,suspended:true,preview,restoredExisting:!!cachedRecord,restoredFrom:source,localAvailable,cloudConfigured:false,signedIn:false,pending:false,revision:0,conflict:false};}};
 }
 function save(){if(preview||applying||!ready)return;const payload=options.read();if(same(payload,record.payload))return;record.payload=payload;record.pending=true;record.savedAt=new Date().toISOString();persist();clearTimeout(cloudTimer);if(session)cloudTimer=setTimeout(()=>sync(),900);}
 function schedule(){if(applying)return;clearTimeout(timer);timer=setTimeout(save,150);}
 function validateConfig(candidate){
  return validateHouseCloudConfig(candidate);
 }
 function setSession(data){session=data?{access_token:data.access_token,refresh_token:data.refresh_token,expires_at:data.expires_at||Math.floor(Date.now()/1000)+(data.expires_in||3600),user:{id:data.user.id,email:data.user.email||''},project:config.url}:null;if(session)writeLocal('session',session);else removeLocal('session');}
 async function request(path,{method='GET',body,auth=true,retry=true}={}){
  if(preview)throw Error('检测模式不连接云服务。');
  if(!navigator.onLine)throw Error('当前离线，设置已保存在本机，联网后会重试。');
  if(auth&&session&&session.expires_at<Date.now()/1000+60)await refresh();
  const controller=new AbortController(),abort=setTimeout(()=>controller.abort(),12000);
  try{
   const headers={apikey:config.publishableKey,'Content-Type':'application/json'};if(auth&&session)headers.Authorization='Bearer '+session.access_token;
   const response=await fetch(config.url+path,{method,headers,body:body===undefined?undefined:JSON.stringify(body),signal:controller.signal,cache:'no-store'});
   const text=await response.text();let data=null;try{data=text?JSON.parse(text):null;}catch{}
   if(response.status===401&&auth&&retry&&session){await refresh();return request(path,{method,body,auth,retry:false});}
   if(!response.ok){if(data?.message==='settings_conflict')throw Object.assign(Error('settings_conflict'),{conflict:true});throw Error(response.status===429?'请求过于频繁，请稍后重试。':response.status===401?'登录已过期，请重新登录。':response.status===404?'未找到云端配置表，请先执行部署 SQL。':data?.error_description||data?.msg||data?.message||'云服务请求失败，请检查连接和部署。');}
   return data;
  }catch(error){if(error.name==='AbortError')throw Error('云服务连接超时，本机设置已保留。');throw error;}finally{clearTimeout(abort);}
 }
 async function refresh(){const old=session;if(!old)throw Error('请先登录。');try{const data=await request('/auth/v1/token?grant_type=refresh_token',{method:'POST',body:{refresh_token:old.refresh_token},auth:false});if(session===old)setSession(data);}catch(error){if(session===old&&/expired|invalid|过期|refresh_token/i.test(error.message)){setSession(null);renderAccount();}throw error;}}
 function renderAccount(){const connected=!!config;$('cloudAuth').hidden=!connected||!!session;$('cloudAccount').hidden=!session;$('cloudIdentity').textContent=session?'已登录：'+session.user.email:'';$('cloudProjectUrl').value=config?.url||'';$('cloudPublicKey').value=config?.publishableKey||'';if(!connected)status('云同步尚未连接。创建项目后填写公开连接信息即可启用。');else if(!session)status('云服务已连接，登录后自动同步个人设置。');}
 function showConflict(remote){conflict=remote;$('cloudConflict').hidden=false;$('cloudConflict').open=true;status('发现不同版本，请选择保留云端或本机设置。',true);}
 async function readRemote(){const rows=await request('/rest/v1/viewer_settings?select=payload,revision,updated_at&user_id=eq.'+encodeURIComponent(session.user.id));const row=rows?.[0];if(row&&!validPayload(row.payload))throw Error('云端设置格式不兼容，本机设置已保留。');return row||null;}
 function acceptRemote(remote){restore(remote.payload);record={payload:options.read(),pending:false,revision:Number(remote.revision),savedAt:remote.updated_at};persist();conflict=null;$('cloudConflict').hidden=true;status('已从云端恢复设置，后续修改会自动同步。');}
 async function upload(activeEpoch){
  const payload=copy(record.payload),result=await request('/rest/v1/rpc/save_viewer_settings',{method:'POST',body:{p_payload:payload,p_expected_revision:record.revision}}),row=Array.isArray(result)?result[0]:result;
  if(activeEpoch!==epoch)return;
  if(!row||!Number.isSafeInteger(Number(row.revision)))throw Error('云端保存结果无效，本机设置已保留。');
  record.revision=Number(row.revision);record.pending=!same(record.payload,payload);persist();status(record.pending?'最新修改等待同步…':'已同步到云端 · '+new Date().toLocaleTimeString('zh-CN',{hour:'2-digit',minute:'2-digit'}));
 }
 async function sync(){
  save();if(!session||busy||conflict||!navigator.onLine)return;
  busy=true;const activeEpoch=epoch;try{const remote=await readRemote();if(!session||activeEpoch!==epoch)return;save();if(remote){if(Number(remote.revision)!==record.revision){if(record.pending&&!same(record.payload,remote.payload)){showConflict(remote);return;}acceptRemote(remote);return;}if(!record.pending){status('云端设置已是最新。');return;}}else record.revision=0;
   await upload(activeEpoch);
  }catch(error){if(activeEpoch!==epoch)return;if(error.conflict){try{const remote=await readRemote();if(remote&&activeEpoch===epoch)showConflict(remote);}catch{status('云端版本发生变化，请稍后重试。',true);}}else status(error.message,true);}finally{busy=false;if(session&&record.pending&&!conflict)clearTimeout(cloudTimer),cloudTimer=setTimeout(()=>sync(),15000);}
 }
 async function activate(data){
  const fallback=account==='guest'?record.payload:defaults;epoch++;setSession(data);account=session.user.id;record=loadRecord(keyFor(),fallback);restore(record.payload);renderAccount();status('正在读取账号设置…');await sync();
 }
 function signOut(){save();const token=session?.access_token,oldConfig=config;epoch++;setSession(null);account='guest';record=loadRecord('guest',defaults);restore(record.payload);conflict=null;$('cloudConflict').hidden=true;renderAccount();if(token&&navigator.onLine)fetch(oldConfig.url+'/auth/v1/logout?scope=local',{method:'POST',headers:{apikey:oldConfig.publishableKey,Authorization:'Bearer '+token}}).catch(()=>{});}
 // Track settings only, never login fields, exported tokens or camera movement.
 for(const event of ['input','change'])document.addEventListener(event,e=>{if(e.target.matches('#showLights')||e.target.closest('#sidebar')&&!e.target.closest('#settingsStorage'))schedule();});
 document.addEventListener('click',e=>{if(e.target.closest('button[data-time], [data-door], #openAllDoors, #closeAllDoors, #resetFinishes'))schedule();});
 $('exportSettings').onclick=()=>{save();const blob=new Blob([JSON.stringify(record.payload,null,2)],{type:'application/json'}),url=URL.createObjectURL(blob),a=document.createElement('a');a.href=url;a.download='PHMT-settings.json';a.click();setTimeout(()=>URL.revokeObjectURL(url),2000);};
 $('importSettings').onclick=()=>$('settingsFile').click();
 $('settingsFile').onchange=async e=>{const file=e.target.files[0];try{if(!file)return;if(file.size>64000)throw Error('设置文件过大。');const payload=JSON.parse(await file.text());if(!validPayload(payload))throw Error('设置文件格式无效。');restore(payload);save();$('localSaveStatus').textContent='已导入设置并保存在此浏览器。';}catch(error){$('localSaveStatus').textContent=error.message;}finally{e.target.value='';}};
 $('cloudConnect').onclick=()=>{if(preview){status('检测模式不连接云服务。');return;}try{const next=validateConfig({url:$('cloudProjectUrl').value.trim(),publishableKey:$('cloudPublicKey').value.trim()});if(!next)throw Error('请填写项目地址和公开连接密钥。');if(session)signOut();epoch++;config=next;writeLocal('config',config);renderAccount();}catch(error){status(error.message,true);}};
 $('cloudSendCode').onclick=async()=>{const email=$('cloudEmail').value.trim();if(!$('cloudEmail').checkValidity()||!email){status('请填写有效邮箱。',true);return;}const b=$('cloudSendCode');b.disabled=true;try{await request('/auth/v1/otp',{method:'POST',body:{email,create_user:true},auth:false});status('验证码已发送，请检查邮箱；有效期以邮件说明为准。');}catch(error){status(error.message,true);}finally{b.disabled=false;}};
 $('cloudVerify').onclick=async()=>{const email=$('cloudEmail').value.trim(),token=$('cloudCode').value.trim();if(!email||!/^\d{6,10}$/.test(token)){status('请填写邮箱及邮件中的验证码。',true);return;}const b=$('cloudVerify');b.disabled=true;try{const data=await request('/auth/v1/verify',{method:'POST',body:{email,token,type:'email'},auth:false});$('cloudCode').value='';await activate(data);}catch(error){status(error.message,true);}finally{b.disabled=false;}};
 $('cloudSyncNow').onclick=()=>sync();$('cloudSignOut').onclick=signOut;
 $('cloudUseRemote').onclick=()=>{if(conflict)acceptRemote(conflict);};
 $('cloudUseLocal').onclick=()=>{if(!conflict)return;record.revision=Number(conflict.revision);record.pending=true;conflict=null;$('cloudConflict').hidden=true;persist();sync();};
 window.addEventListener('online',()=>sync());window.addEventListener('pagehide',()=>{clearTimeout(timer);save();});window.addEventListener('focus',()=>sync());
 window.addEventListener('storage',e=>{try{if(e.key===prefix+keyFor()&&e.newValue){const incoming=JSON.parse(e.newValue);if(validPayload(incoming?.payload)&&!record.pending){record=incoming;restore(record.payload);}}}catch{}});
 setInterval(()=>{if(!document.hidden)sync();},60000);
 try{if(!preview)config=validateConfig(window.HOUSE_CLOUD_CONFIG)||validateConfig(readLocal('config'));}catch{status('云服务连接信息无效，请重新填写。',true);}
 record=loadRecord('guest',defaults);restore(record.payload);const cached=readLocal('session');
 if(config&&cached?.project===config.url&&cached.user?.id&&cached.refresh_token&&cached.access_token){session=cached;account=session.user.id;record=loadRecord(keyFor(),defaults);restore(record.payload);}
 ready=true;persist();renderAccount();if(session)sync();
 return {get diagnostics(){return {preview,localAvailable,cloudConfigured:!!config,signedIn:!!session,pending:!!record.pending,revision:record.revision,conflict:!!conflict};}};
}

/* One optional, dismissible support prompt after one minute of visible browsing. */
function createHouseAppreciation(options) {
  'use strict';
  const overlay = document.getElementById('appreciationDialog');
  const sheet = overlay.querySelector('[role="dialog"]');
  const closeButton = document.getElementById('closeAppreciation');
  let started = false, shown = false, remaining = 60000, timer = null, since = 0, previousFocus = null;

  function close() {
    if (overlay.hidden) return;
    overlay.hidden = true;
    if (previousFocus && document.documentElement.contains(previousFocus) && typeof previousFocus.focus === 'function') previousFocus.focus();
  }

  function show() {
    shown = true;
    previousFocus = document.activeElement;
    options.onOpen();
    overlay.hidden = false;
    closeButton.focus();
  }

  function due() {
    timer = null;
    remaining = 0;
    if (document.hidden || shown) return;
    if (!window.houseBoot.ready || options.isBusy()) {
      since = performance.now();
      timer = setTimeout(due, 1000);
      return;
    }
    show();
  }

  function pause() {
    if (timer === null) return;
    remaining = Math.max(0, remaining - (performance.now() - since));
    clearTimeout(timer);
    timer = null;
  }

  function resume() {
    if (!started || shown || timer !== null || document.hidden) return;
    since = performance.now();
    timer = setTimeout(due, remaining);
  }

  closeButton.addEventListener('click', close);
  document.getElementById('dismissAppreciation').addEventListener('click', close);
  overlay.addEventListener('click', event => { if (event.target === overlay) close(); });
  document.addEventListener('keydown', event => {
    if (overlay.hidden) return;
    if (event.key === 'Escape') {
      event.preventDefault();
      event.stopImmediatePropagation();
      close();
    } else if (event.key === 'Tab') {
      const focusable = Array.from(sheet.querySelectorAll('button:not([disabled]),a[href]'));
      const first = focusable[0], last = focusable[focusable.length - 1];
      if (event.shiftKey && (document.activeElement === first || !sheet.contains(document.activeElement))) {
        event.preventDefault(); last.focus();
      } else if (!event.shiftKey && (document.activeElement === last || !sheet.contains(document.activeElement))) {
        event.preventDefault(); first.focus();
      }
    }
  }, true);
  document.addEventListener('visibilitychange', () => { if (document.hidden) pause(); else resume(); });
  window.addEventListener('pagehide', pause);
  window.addEventListener('pageshow', resume);

  return {
    start() { if (started) return; started = true; resume(); },
    get diagnostics() { return { delayMs:60000, shown, open:!overlay.hidden, remainingMs:Math.max(0, remaining - (timer !== null && remaining > 0 ? performance.now() - since : 0)), visibleTimeOnly:true, oncePerPage:true }; }
  };
}

/* WebGL1 enhancements: cached room reflections and depth-aware contact occlusion.
   These complement the architectural bake; they do not perform path tracing. */
function createHouseRenderQuality(options){
 'use strict';
 const {renderer,scene,rooms,sourceTarget,aaMaterial,mobile}=options;
 const side=()=>options.sideSign?.()||1;
 const $=id=>document.getElementById(id),gl=renderer.getContext();
 const depthSupported=!!(renderer.capabilities.isWebGL2||renderer.extensions.get('WEBGL_depth_texture'));
 // Mobile/WebView texture precision differs from a desktop with a mobile UA.
 // Keep the baked shadows and room reflections, without screen-depth AO there.
 const screenAOAllowed=depthSupported&&!mobile&&renderer.capabilities.precision==='highp';
 const hdrSupported=!!(renderer.capabilities.isWebGL2||(renderer.extensions.has('OES_texture_half_float')&&renderer.extensions.has('OES_texture_half_float_linear')&&renderer.extensions.has('EXT_color_buffer_half_float')));
 const state={quality:'auto',effective:mobile?'balanced':'high',ao:false,probeRoom:null,captures:0,revision:0,reflectionError:null,reflectionSource:'dynamic scene capture',probeReady:false};
 const cache=new Map(),registered=new Set(),pmrem=new THREE.PMREMGenerator(renderer);
 let dirtyAt=0,capturing=false,aoSize=new THREE.Vector2(1,1),lastMode='orbit';
 const matrixInverse=new THREE.Matrix4(),projection=new THREE.Matrix4();
 if(screenAOAllowed){sourceTarget.depthTexture=new THREE.DepthTexture(1,1,THREE.UnsignedIntType);sourceTarget.depthTexture.format=THREE.DepthFormat;sourceTarget.dispose();}
 const aoTarget=new THREE.WebGLRenderTarget(1,1,{minFilter:THREE.LinearFilter,magFilter:THREE.LinearFilter,depthBuffer:false,stencilBuffer:false});
 const kernel=[];for(let i=0;i<20;i++){const a=i*2.39996323,z=.18+.74*((i*.61803398875)%1),s=.18+.82*((i+1)/20)**1.6;kernel.push(new THREE.Vector3(Math.cos(a)*Math.sqrt(1-z*z)*s,Math.sin(a)*Math.sqrt(1-z*z)*s,z*s));}
 const aoUniforms={depthMap:{value:sourceTarget.depthTexture||null},inverseProjection:{value:matrixInverse},projection:{value:projection},pixel:{value:new THREE.Vector2(1,1)},kernel:{value:kernel},sampleCount:{value:20},radius:{value:.28}};
 const aoMaterial=new THREE.ShaderMaterial({depthTest:false,depthWrite:false,toneMapped:false,uniforms:aoUniforms,vertexShader:THREE.FXAAShader.vertexShader,fragmentShader:`
 varying vec2 vUv;uniform highp sampler2D depthMap;uniform mat4 inverseProjection,projection;uniform vec2 pixel;uniform vec3 kernel[20];uniform int sampleCount;uniform float radius;
 vec3 positionAt(vec2 uv){float d=texture2D(depthMap,uv).r;vec4 p=inverseProjection*vec4(uv*2.0-1.0,d*2.0-1.0,1.0);return p.xyz/p.w;}
 void main(){float d=texture2D(depthMap,vUv).r;if(d>.999999){gl_FragColor=vec4(1.0);return;}vec3 p=positionAt(vUv);
 // A wider baseline stabilizes normals on quantized mobile depth buffers.
 vec3 l=positionAt(vUv-vec2(pixel.x*3.0,0.0)),r=positionAt(vUv+vec2(pixel.x*3.0,0.0)),b=positionAt(vUv-vec2(0.0,pixel.y*3.0)),t=positionAt(vUv+vec2(0.0,pixel.y*3.0));
 vec3 dx=abs(r.z-p.z)<abs(l.z-p.z)?r-p:p-l,dy=abs(t.z-p.z)<abs(b.z-p.z)?t-p:p-b,n=normalize(cross(dx,dy));if(dot(n,-p)<0.0)n=-n;
 float angle=fract(sin(dot(floor(gl_FragCoord.xy),vec2(12.9898,78.233)))*43758.5453)*6.2831853;
 vec3 tangent=normalize(cross(n,abs(n.z)<.9?vec3(0.0,0.0,1.0):vec3(0.0,1.0,0.0))),bitangent=cross(n,tangent),a=tangent*cos(angle)+bitangent*sin(angle),c=-tangent*sin(angle)+bitangent*cos(angle);mat3 basis=mat3(a,c,n);
 // Screen-depth ordering alone mistakes a sloped plane for an occluder.
 // Require a hit above its receiver plane; budget for 16-bit depth error.
 float depthStep=abs(inverseProjection[2][3])*p.z*p.z/32768.0,bias=max(.018,depthStep*2.0);
 float blocked=0.0,weight=0.0;for(int i=0;i<20;i++){if(i>=sampleCount)break;vec3 s=p+n*.012+basis*kernel[i]*radius;vec4 q=projection*vec4(s,1.0);vec2 uv=q.xy/q.w*.5+.5;if(q.w<=0.0||uv.x<0.0||uv.y<0.0||uv.x>1.0||uv.y>1.0)continue;vec3 hit=positionAt(uv),delta=hit-p;float range=1.0-smoothstep(radius*.6,radius*1.8,length(delta));float abovePlane=smoothstep(bias,bias*2.0,dot(n,delta));blocked+=step(s.z+bias,hit.z)*abovePlane*range;weight+=1.0;}
 float ao=1.0-.76*blocked/max(weight,1.0);gl_FragColor=vec4(vec3(max(.42,ao)),1.0);}
 `});
 const postScene=new THREE.Scene(),postCamera=new THREE.OrthographicCamera(-1,1,1,-1,0,1);postScene.add(new THREE.Mesh(new THREE.PlaneGeometry(2,2),aoMaterial));
 const composite={houseAO:{value:aoTarget.texture},houseDepth:{value:sourceTarget.depthTexture||null},houseAOPixel:{value:new THREE.Vector2(1,1)},houseAOEnabled:{value:0},houseInverseProjection:{value:matrixInverse}};
 Object.assign(aaMaterial.uniforms,composite);
 const compositeGLSL=`
 float houseViewZ(vec2 uv){vec4 p=houseInverseProjection*vec4(uv*2.0-1.0,texture2D(houseDepth,uv).r*2.0-1.0,1.0);return p.z/p.w;}
 float houseContactAO(vec2 uv){float z=houseViewZ(uv),sum=0.0,w=0.0;for(int x=-1;x<=1;x++)for(int y=-1;y<=1;y++){vec2 off=vec2(float(x),float(y))*houseAOPixel*1.3;float weight=exp(-abs(houseViewZ(uv+off)-z)*45.0)*(x==0&&y==0?2.0:1.0);sum+=texture2D(houseAO,uv+off).r*weight;w+=weight;}return sum/max(w,.0001);}
 `;
 if(screenAOAllowed){
 aaMaterial.fragmentShader='uniform sampler2D houseAO;uniform highp sampler2D houseDepth;uniform vec2 houseAOPixel;uniform float houseAOEnabled;uniform mat4 houseInverseProjection;\n'+aaMaterial.fragmentShader;
 aaMaterial.fragmentShader=aaMaterial.fragmentShader.replace('void main() {',compositeGLSL+'\nvoid main() {').replace('gl_FragColor.a = texture2D(tDiffuse, vUv).a;','gl_FragColor.a = texture2D(tDiffuse, vUv).a;\nif(houseAOEnabled>0.5){float a=houseContactAO(vUv);gl_FragColor.rgb=pow(pow(max(gl_FragColor.rgb,vec3(0.0)),vec3(2.2))*a,vec3(1.0/2.2));}');
 }
 function apply(){state.quality=$('renderQuality').value;state.effective=state.quality==='auto'?(mobile?'balanced':'high'):state.quality;aoUniforms.sampleCount.value=state.effective==='high'?20:12;state.ao=screenAOAllowed&&state.effective!=='light';$('renderQualityNote').textContent=state.effective==='light'?'轻量：保留烘焙光照与材质纹理。':screenAOAllowed?'分房间场景反射、接触阴影与精细材质；切换灯光后反射自动更新。':'兼容渲染：保留烘焙阴影、房间反射与材质，避免墙顶阴影条纹。';invalidate();options.resize();}
 function invalidate(){state.reflectionSource='awaiting current state';state.probeReady=false;state.revision++;dirtyAt=performance.now();for(const m of registered)m.envMapIntensity=0;}
 for(const event of ['input','change'])document.addEventListener(event,e=>{
  // A visibility toggle keeps the authored static reflection, just like its GI.
  // Dynamic fallback reflections still need to capture the changed scene.
  if(e.target.matches('#showFurniture')&&options.staticLighting?.active)return;
  if(e.target.matches('#showLights')||e.target.closest('#sidebar')&&!e.target.closest('#settingsStorage'))invalidate();
 });
 // body[data-time] labels the scene; only time buttons change its lighting.
 document.addEventListener('click',e=>{if(e.target.closest('button[data-time],[data-door],#openAllDoors,#closeAllDoors,#decorShortcut,#resetFinishes'))invalidate();});
 function register(){scene.traverse(object=>{for(const m of Array.isArray(object.material)?object.material:[object.material]){if(!m?.isMeshStandardMaterial||registered.has(m))continue;if(!m.userData.houseRoom&&m.metalness>.1){let indoors=false;for(let parent=object;parent;parent=parent.parent)if(parent===options.root)indoors=true;if(indoors){const p=new THREE.Vector3();object.getWorldPosition(p);const x=side()*p.x+3.1,z=p.z+6.25;m.userData.houseRoom=rooms.filter(r=>!r.id.startsWith('equipment')).reduce((best,r)=>{const d=Math.hypot(x-THREE.MathUtils.clamp(x,r.x,r.x+r.w),z-THREE.MathUtils.clamp(z,r.z,r.z+r.d));return !best||d<best.d?{r,d}:best;},null)?.r.id;}}if(!m.userData.houseRoom)continue;registered.add(m);const base=m.onBeforeCompile,key=m.customProgramCacheKey;
   const room=rooms.find(r=>r.id===m.userData.houseRoom);if(!room)continue;m.envMapIntensity=0;
   const bounds={min:new THREE.Vector3(room.x-3.1,.02,room.z-6.25),max:new THREE.Vector3(room.x+room.w-3.1,2.8,room.z+room.d-6.25)},origin=new THREE.Vector3(room.x+room.w/2-3.1,1.45,room.z+room.d/2-6.25);
   m.userData.houseProbe={bounds,origin,mirror:{value:1}};m.onBeforeCompile=shader=>{base.call(m,shader);if(!shader.fragmentShader.includes('houseBakedEnabled')){shader.uniforms.houseBakedEnabled={value:0};shader.fragmentShader='uniform float houseBakedEnabled;\n'+shader.fragmentShader;}shader.uniforms.houseProbeMirror=m.userData.houseProbe.mirror;shader.uniforms.houseProbeMin={value:bounds.min};shader.uniforms.houseProbeMax={value:bounds.max};shader.uniforms.houseProbeOrigin={value:origin};shader.vertexShader='varying vec3 houseReflectionPosition;\n'+shader.vertexShader;shader.vertexShader=shader.vertexShader.replace('#include <project_vertex>','#include <project_vertex>\nhouseReflectionPosition=(modelMatrix*vec4(transformed,1.0)).xyz;');shader.fragmentShader='varying vec3 houseReflectionPosition;uniform vec3 houseProbeMin,houseProbeMax,houseProbeOrigin;uniform float houseProbeMirror;\n'+shader.fragmentShader;
    let chunk=THREE.ShaderChunk.envmap_physical_pars_fragment;chunk=chunk.replace('reflectVec = inverseTransformDirection( reflectVec, viewMatrix );',`reflectVec = inverseTransformDirection( reflectVec, viewMatrix );
     vec3 invRay=sign(reflectVec)/max(abs(reflectVec),vec3(.00001));vec3 farPlane=max((houseProbeMax-houseReflectionPosition)*invRay,(houseProbeMin-houseReflectionPosition)*invRay);float distanceToWall=min(min(farPlane.x,farPlane.y),farPlane.z);if(distanceToWall>0.0)reflectVec=houseReflectionPosition+reflectVec*distanceToWall-houseProbeOrigin;reflectVec.x*=houseProbeMirror;`);
    shader.fragmentShader=shader.fragmentShader.replace('#include <envmap_physical_pars_fragment>',chunk);
    // The bake/furnishing shader already supplies diffuse GI. Reflection adds specular only.
    shader.fragmentShader=shader.fragmentShader.replace('#include <lights_fragment_end>','#if defined(USE_ENVMAP) && defined(STANDARD)\nif(houseBakedEnabled>0.5)iblIrradiance=vec3(0.0);\n#endif\n#include <lights_fragment_end>');};m.customProgramCacheKey=()=>key.call(m)+'-room-reflection-v14';m.needsUpdate=true;
  }});
 }
 function capture(room){
  // Blending glass in an RGBE render target corrupts its shared exponent.
  // Capture in linear half float where supported, otherwise bounded linear RGBA8.
  const resolution=mobile?64:128,rt=new THREE.WebGLCubeRenderTarget(resolution,{format:THREE.RGBAFormat,type:hdrSupported?THREE.HalfFloatType:THREE.UnsignedByteType,encoding:THREE.LinearEncoding,generateMipmaps:false,minFilter:THREE.LinearFilter});
  const cube=new THREE.CubeCamera(.04,1000,rt),origin=new THREE.Vector3(side()*(room.x+room.w/2-3.1),1.45,room.z+room.d/2-6.25);cube.position.copy(origin);cube.updateMatrixWorld(true);
  const saved={target:renderer.getRenderTarget(),tone:renderer.toneMapping,exposure:renderer.toneMappingExposure,shadow:renderer.shadowMap.autoUpdate,background:scene.background,clear:renderer.getClearColor(new THREE.Color()),alpha:renderer.getClearAlpha()},strengths=[];let captured=false;
  for(const m of registered){strengths.push([m,m.envMapIntensity]);m.envMapIntensity=0;}
  try{capturing=true;scene.background=null;renderer.setClearColor(0,0);renderer.toneMapping=THREE.NoToneMapping;renderer.toneMappingExposure=1;options.tickEnvironment(cube);options.captureScene(cube);const filtered=pmrem.fromCubemap(rt.texture);const old=cache.get(room.id);if(old)old.target.dispose();cache.set(room.id,{target:filtered,revision:state.revision});state.captures++;
   for(const m of registered)if(m.userData.houseRoom===room.id){m.envMap=filtered.texture;m.userData.houseProbe.origin.copy(origin);m.userData.houseProbe.mirror.value=1;m.envMapIntensity=m.userData.houseReflectionStrength??1;m.needsUpdate=true;}captured=true;
  }finally{for(const [m,strength] of strengths)if(!captured||m.userData.houseRoom!==room.id)m.envMapIntensity=strength;scene.background=saved.background;renderer.setClearColor(saved.clear,saved.alpha);renderer.toneMapping=saved.tone;renderer.toneMappingExposure=saved.exposure;renderer.shadowMap.autoUpdate=saved.shadow;renderer.setRenderTarget(saved.target);rt.dispose();capturing=false;}
 }
 const pending=new Set();
 function installStatic(room,texture,revision){
  if(!texture||state.revision!==revision||!options.staticLighting?.active)return;
  const filtered=pmrem.fromEquirectangular(texture),old=cache.get(room.id);if(old)old.target.dispose();cache.set(room.id,{target:filtered,revision:state.revision,source:'Blender Cycles static'});
  for(const m of registered)if(m.userData.houseRoom===room.id){m.envMap=filtered.texture;m.userData.houseProbe.mirror.value=side();m.envMapIntensity=m.userData.houseReflectionStrength??1;m.needsUpdate=true;}state.captures++;state.reflectionSource='Blender Cycles static bases + PMREM';
 }
 function prepare(camera,mode,ready){
  const orbit=mode==='orbit'&&!options.isOverview?.(),enabled=state.effective!=='light'&&(mode==='walk'||orbit);composite.houseAOEnabled.value=enabled&&mode==='walk'&&state.ao&&!options.staticLighting?.active?1:0;
  if(lastMode!==mode){invalidate();lastMode=mode;}projection.copy(camera.projectionMatrix);matrixInverse.copy(camera.projectionMatrixInverse);
  if(!enabled){for(const m of registered)m.envMapIntensity=0;state.probeRoom=null;return;}
  if(!ready||capturing||performance.now()-dirtyAt<180)return;
  register();for(const m of registered){const r=rooms.find(r=>r.id===m.userData.houseRoom),p=m.userData.houseProbe;if(!r||!p)continue;const a=side()*(r.x-3.1),b=side()*(r.x+r.w-3.1);p.bounds.min.x=Math.min(a,b);p.bounds.max.x=Math.max(a,b);p.origin.x=side()*(r.x+r.w/2-3.1);}
  if(orbit){
   // A dollhouse reveals several rooms at once. Capture one local linear cube
   // per frame from the current displayed scene; no panorama downloads and no
   // reuse of cutaway captures as the authored interior reflection.
   const targets=rooms.filter(r=>!r.id.startsWith('equipment')&&[...registered].some(m=>m.userData.houseRoom===r.id)),missing=targets.find(r=>cache.get(r.id)?.revision!==state.revision||cache.get(r.id)?.source!=='cutaway scene capture');
   for(const m of registered){const stored=cache.get(m.userData.houseRoom);m.envMapIntensity=stored?.revision===state.revision?(m.userData.houseReflectionStrength??1):0;}
   if(missing&&options.staticLighting?.diagnostics.ready&&!/decoding|loading/.test(options.staticLighting.diagnostics.reason)){capture(missing);cache.get(missing.id).source='cutaway scene capture';state.reflectionSource='cutaway scene capture + PMREM';}
   state.probeRoom=null;state.orbitProbeCount=targets.filter(r=>cache.get(r.id)?.revision===state.revision&&cache.get(r.id)?.source==='cutaway scene capture').length;state.orbitProbeExpected=targets.length;state.probeReady=state.orbitProbeCount===targets.length;return;
  }
  const x=side()*camera.position.x+3.1,z=camera.position.z+6.25,room=rooms.find(r=>x>r.x&&x<r.x+r.w&&z>r.z&&z<r.z+r.d);if(!room)return;state.probeRoom=room.id;
  for(const m of registered){const current=cache.get(m.userData.houseRoom);m.envMapIntensity=m.envMap&&current?.revision===state.revision?(m.userData.houseReflectionStrength??1):0;}
  const stored=cache.get(room.id);state.probeReady=!!stored&&stored.revision===state.revision;if((!stored||stored.revision!==state.revision)&&!state.reflectionError){try{
   if(options.staticLighting?.active){const revision=state.revision,key=revision+'-'+room.id;if(!pending.has(key)){pending.add(key);options.staticLighting.reflection(room.id).then(texture=>{try{installStatic(room,texture,revision);}catch(error){state.reflectionError=error.message;}finally{pending.delete(key);}}).catch(error=>{pending.delete(key);state.reflectionError=error.message;});}}
   else{capture(room);state.reflectionSource='dynamic scene capture';}
  }catch(error){state.reflectionError=error.message;console.warn('Room reflection fallback:',error.message);}}
 }
 function occlusion(){if(!composite.houseAOEnabled.value)return;renderer.setRenderTarget(aoTarget);renderer.render(postScene,postCamera);}
 function resize(width,height){const scale=state.effective==='high'?.7:.5;aoSize.set(Math.max(1,Math.round(width*scale)),Math.max(1,Math.round(height*scale)));aoTarget.setSize(aoSize.x,aoSize.y);aoUniforms.pixel.value.set(1/width,1/height);composite.houseAOPixel.value.set(1/aoSize.x,1/aoSize.y);}
 $('renderQuality').onchange=apply;apply();
 return {prepare,occlusion,resize,invalidate,get diagnostics(){return {...state,hdrSupported,depthSupported,screenAOAllowed,aoPolicy:mobile?'mobile-baked-shadows':screenAOAllowed?'highp-screen-depth':'precision-or-extension-fallback',depthTextureAttached:!!sourceTarget.depthTexture,shaderPrecision:renderer.capabilities.precision,aoSize:aoSize.toArray(),samples:aoUniforms.sampleCount.value,probeResolution:mobile?64:128,cachedRooms:[...cache.keys()],materials:registered.size,mode:lastMode,activeAO:options.staticLighting?.active?'Cycles baked AO':state.ao?'screen-depth AO':'compatible shadows',reflection:'Scene-captured linear cubemap + PMREM, room bounds projection; cached on scene changes',pathTracing:false};}};
}

/* Optional geometry diagnostics. Originals are restored before every return;
   debug colors never enter reflection capture, bake data or exposure metering. */
function createHouseDebugView({renderer,scene}){
 const select=document.getElementById('debugView'),glass=document.getElementById('debugGlass'),note=document.getElementById('debugViewNote'),cache=new Map(),ray=new THREE.Raycaster();
 let mode='normal',picked=null,draws=0;
 const flat=new THREE.MeshBasicMaterial({vertexColors:true,toneMapped:false,fog:false}),wire=new THREE.MeshBasicMaterial({color:0xa8e5c9,wireframe:true,toneMapped:false,fog:false}),normal=new THREE.MeshNormalMaterial({toneMapped:false,fog:false});
 const depth=new THREE.ShaderMaterial({uniforms:{near:{value:.04},far:{value:1000}},vertexShader:'varying float viewDepth;void main(){vec4 p=vec4(position,1.0);\n#ifdef USE_INSTANCING\np=instanceMatrix*p;\n#endif\nvec4 v=modelViewMatrix*p;viewDepth=-v.z;gl_Position=projectionMatrix*v;}',fragmentShader:'varying float viewDepth;uniform float near,far;void main(){float d=1.0-log2(1.0+max(0.0,viewDepth-near))/log2(1.0+far-near);gl_FragColor=vec4(vec3(d),1.0);}',toneMapped:false,fog:false});
 const modes={surface:flat,wireframe:wire,normals:normal,depth},materialSides=new Map();
 function materialFor(source){const key=mode+'|'+source.side;if(!materialSides.has(key)){const m=modes[mode].clone();m.side=source.side;materialSides.set(key,m);}const m=materialSides.get(key);if(mode==='depth'){m.uniforms.near.value=depth.uniforms.near.value;m.uniforms.far.value=depth.uniforms.far.value;}return m;}
 function visible(o){for(let p=o;p;p=p.parent)if(!p.visible)return false;return true;}
 function eligible(o){return o.isMesh&&visible(o)&&o.geometry?.attributes.position&&!(o.geometry.type==='SphereGeometry'&&o.geometry.parameters.radius>=400);}
 function transparent(o){return (Array.isArray(o.material)?o.material:[o.material]).every(m=>m.transparent||m.colorWrite===false);}
 function geometry(o,index){const old=cache.get(o);if(old?.source===o.geometry)return old.geometry;if(old)old.geometry.dispose();const g=o.geometry.index?o.geometry.toNonIndexed():o.geometry.clone(),colors=new Float32Array(g.attributes.position.count*3),c=new THREE.Color();
  for(let i=0;i<g.attributes.position.count;i+=3){let h=(Math.imul(o.id+1,73856093)^Math.imul(i/3+1,19349663))>>>0;c.setHSL((h%997)/997,.58,.48);for(let j=0;j<3;j++)c.toArray(colors,(i+j)*3);}g.setAttribute('color',new THREE.BufferAttribute(colors,3));cache.set(o,{source:o.geometry,geometry:g});return g;}
 function summary(camera){const gl=renderer.getContext();note.textContent=mode==='normal'?'调试只影响当前显示，退出后恢复正常材质与曝光。':'调试中 · '+select.selectedOptions[0].textContent+'；深度 '+gl.getParameter(gl.DEPTH_BITS)+' 位，近/远裁剪 '+camera.near.toFixed(2)+' / '+camera.far.toFixed(0)+' m。'+(picked?'选中：'+picked.name+'，面 '+picked.face+'，距离 '+picked.distance.toFixed(3)+' m。':'点击模型可查看命中表面。');}
 select.addEventListener('change',()=>{mode=select.value;picked=null;document.body.dataset.debugView=mode;if(mode==='normal')summary({near:0,far:0});});
 return {get active(){return mode!=='normal'},render(camera){const records=[],bg=scene.background,fog=scene.fog,live=new Set();let index=0;try{scene.background=new THREE.Color('#182127');scene.fog=null;depth.uniforms.near.value=camera.near;depth.uniforms.far.value=camera.far;
   scene.traverse(o=>{live.add(o);if((o.isSprite||o.isLine||o.geometry?.type==='SphereGeometry'&&o.geometry.parameters.radius>=400)&&o.visible){records.push({o,visible:true});o.visible=false;return;}if(!eligible(o))return;if(transparent(o)&&!glass.checked){records.push({o,visible:true});o.visible=false;return;}const g=mode==='surface'?geometry(o,index++):null;records.push({o,material:o.material,geometry:o.geometry});o.material=Array.isArray(o.material)?o.material.map(materialFor):materialFor(o.material);if(g)o.geometry=g;});
   for(const [mesh,c] of cache)if(!live.has(mesh)){c.geometry.dispose();cache.delete(mesh);}
   renderer.setRenderTarget(null);renderer.render(scene,camera);draws++;summary(camera);
  }finally{for(const r of records){if(r.material){r.o.material=r.material;r.o.geometry=r.geometry}else r.o.visible=r.visible;}scene.background=bg;scene.fog=fog;}
 },pick(x,y,camera){const b=renderer.domElement.getBoundingClientRect();ray.setFromCamera(new THREE.Vector2((x-b.left)/b.width*2-1,1-(y-b.top)/b.height*2),camera);const hit=ray.intersectObjects(scene.children,true).find(h=>eligible(h.object)&&(!transparent(h.object)||glass.checked));picked=hit?{name:hit.object.name||'mesh '+hit.object.id,face:hit.faceIndex,distance:hit.distance,bakeId:hit.object.userData.bakeId??null,point:hit.point.toArray()}:null;summary(camera);},get diagnostics(){return {mode,active:mode!=='normal',includeTransparent:glass.checked,picked,draws,cachedGeometries:cache.size,changesModel:false,metersDebugPixels:false};}};
}

/* Render-only union of coincident, equally-facing architectural surfaces.
   The source scene/bake geometry remains intact. Generated vertices interpolate
   every original attribute, including uv2 and the fixed-lighting atlas UV. */
function createHouseSurfaceOwnership({root}){
 let signature='',entries=[],stats={repairs:0,removedArea:0,inputTriangles:0,outputTriangles:0,buildMs:0};
 const cross=(a,b)=>a[0]*b[1]-a[1]*b[0],area=p=>Math.abs(p.reduce((s,a,i)=>s+cross(a,p[(i+1)%p.length]),0))/2;
 function split(poly,a,b,inside){const out=[],edge=[b[0]-a[0],b[1]-a[1]];for(let i=0;i<poly.length;i++){const p=poly[i],q=poly[(i+1)%poly.length],x=cross(edge,[p[0]-a[0],p[1]-a[1]]),y=cross(edge,[q[0]-a[0],q[1]-a[1]]),px=inside?x>=-1e-10:x<=1e-10,qx=inside?y>=-1e-10:y<=1e-10;if(px)out.push(p);if(px!==qx&&Math.abs(x-y)>1e-12){const t=x/(x-y);out.push([p[0]+(q[0]-p[0])*t,p[1]+(q[1]-p[1])*t]);}}return out;}
 function subtract(poly,triangle){let inside=poly;const outside=[];for(let i=0;i<3;i++){const a=triangle[i],b=triangle[(i+1)%3],part=split(inside,a,b,false);if(part.length>=3&&area(part)>1e-9)outside.push(part);inside=split(inside,a,b,true);if(inside.length<3)return [poly];}return area(inside)>1e-8?outside:[poly];}
 function build(meshes,key){const start=performance.now();for(const e of entries)e.clean.dispose();entries=[];const planes=new Map(),inverse=root.matrixWorld.clone().invert();stats={repairs:0,removedArea:0,inputTriangles:0,outputTriangles:0,buildMs:0};
  for(const mesh of meshes){const source=mesh.geometry,matrix=inverse.clone().multiply(mesh.matrixWorld),p=source.attributes.position,index=source.index,indices=index?Array.from(index.array):Array.from({length:p.count},(_,i)=>i),attributes=Object.entries(source.attributes),out=Object.fromEntries(attributes.map(([k])=>[k,[]])),groups=[];let changed=false;
   for(let offset=0;offset<indices.length;offset+=3){stats.inputTriangles++;const ids=indices.slice(offset,offset+3),world=ids.map(i=>new THREE.Vector3().fromBufferAttribute(p,i).applyMatrix4(matrix)),n=new THREE.Vector3().subVectors(world[1],world[0]).cross(new THREE.Vector3().subVectors(world[2],world[0])),length=n.length();n.divideScalar(length||1);const axis=Math.abs(n.x)>.99999?0:Math.abs(n.y)>.99999?1:Math.abs(n.z)>.99999?2:-1,axes=[0,1,2].filter(a=>a!==axis),q=world.map(v=>[v.getComponent(axes[0]),v.getComponent(axes[1])]),triangle=axis>=0&&cross([q[1][0]-q[0][0],q[1][1]-q[0][1]],[q[2][0]-q[0][0],q[2][1]-q[0][1]])<0?[q[0],q[2],q[1]]:q;let polygons=[q];
    if(axis>=0&&length>1e-8){const planeKey=axis+'|'+Math.sign(n.getComponent(axis))+'|'+Math.round(world[0].getComponent(axis)*50000),prior=planes.get(planeKey)||[],lo=[Math.min(...q.map(v=>v[0])),Math.min(...q.map(v=>v[1]))],hi=[Math.max(...q.map(v=>v[0])),Math.max(...q.map(v=>v[1]))];
     for(const cover of prior){if(Math.min(hi[0],cover.hi[0])-Math.max(lo[0],cover.lo[0])<1e-5||Math.min(hi[1],cover.hi[1])-Math.max(lo[1],cover.lo[1])<1e-5)continue;polygons=polygons.flatMap(poly=>subtract(poly,cover.q));if(!polygons.length)break;}
     const remaining=polygons.reduce((s,p)=>s+area(p),0),removed=Math.max(0,area(q)-remaining);if(removed>1e-8){changed=true;stats.repairs++;stats.removedArea+=removed;}prior.push({q:triangle,lo,hi});planes.set(planeKey,prior);
    }
    const group=source.groups.find(g=>offset>=g.start&&offset<g.start+g.count),materialIndex=group?.materialIndex||0,begin=out.position.length/3,den=cross([q[1][0]-q[0][0],q[1][1]-q[0][1]],[q[2][0]-q[0][0],q[2][1]-q[0][1]]);
    function emit(v){const u=axis<0||Math.abs(den)<1e-12?null:[cross([v[0]-q[0][0],v[1]-q[0][1]],[q[2][0]-q[0][0],q[2][1]-q[0][1]])/den,cross([q[1][0]-q[0][0],q[1][1]-q[0][1]],[v[0]-q[0][0],v[1]-q[0][1]])/den],weights=u?[1-u[0]-u[1],u[0],u[1]]:v;for(const [name,a] of attributes)for(let k=0;k<a.itemSize;k++)out[name].push(weights.reduce((s,w,j)=>s+w*a.array[ids[j]*a.itemSize+k],0));}
    if(axis<0||length<1e-8){for(let i=0;i<3;i++)emit([i===0?1:0,i===1?1:0,i===2?1:0]);}else for(const poly of polygons)for(let i=1;i<poly.length-1;i++){if(area([poly[0],poly[i],poly[i+1]])<1e-10)continue;emit(poly[0]);emit(poly[i]);emit(poly[i+1]);}
    const count=out.position.length/3-begin;if(count){const last=groups.at(-1);if(last&&last.materialIndex===materialIndex&&last.start+last.count===begin)last.count+=count;else groups.push({start:begin,count,materialIndex});}
   }
   stats.outputTriangles+=out.position.length/9;if(changed){const clean=new THREE.BufferGeometry();for(const [name,a] of attributes)clean.setAttribute(name,new THREE.BufferAttribute(new Float32Array(out[name]),a.itemSize));for(const g of groups)clean.addGroup(g.start,g.count,g.materialIndex);clean.computeBoundingBox();clean.computeBoundingSphere();entries.push({mesh,source,clean});}
  }signature=key;stats.buildMs=performance.now()-start;
 }
 return {begin(state){root.updateMatrixWorld(true);const meshes=[];root.traverseVisible(m=>{if(m.isMesh&&m.userData.bakeId!==undefined&&m.geometry.attributes.normal&&(Array.isArray(m.material)?m.material:[m.material]).every(x=>x.isMeshStandardMaterial&&!x.transparent))meshes.push(m)});const key=state+'|'+meshes.map(m=>m.id+':'+m.geometry.uuid+':'+Object.keys(m.geometry.attributes).join(',')).join(';');if(key!==signature)build(meshes,key);for(const e of entries)e.mesh.geometry=e.clean;return ()=>{for(const e of entries)e.mesh.geometry=e.source};},get diagnostics(){return {...stats,meshes:entries.length,sourceGeometryUnchanged:true,attributeInterpolation:true};}};
}

/* Offline Cycles irradiance/AO and reflection bases. WebGL1 only decodes data.
   Bake validity is checked against layout, door configuration and surface colors;
   Changed settings reuse sky/lamp transport as an approximate indirect basis,
   with live solar blockers and scene reflections, rather than a fixed match. */
function createHouseStaticLighting(options){
 'use strict';
 const {root,renderer}=options,original=window.HOUSE_STATIC_LIGHTING,$=id=>document.getElementById(id);
 const mobileAtlas=!!original?.mobileAtlasSize&&(options.mobile||renderer.capabilities.maxTextureSize<original.atlasSize*2);
 const selectLayouts=layouts=>Object.fromEntries(Object.entries(layouts).map(([key,value])=>[key,{...value,atlas:value.mobileAtlas||value.atlas,reflections:value.mobileReflections||value.reflections}]));
 // Small devices download their own chart-aware reduction. Keep geometry and
 // the sampling/transport quality shared; do not decode an unused large atlas.
 const data=mobileAtlas?{...original,atlasSize:original.mobileAtlasSize,charts:original.mobileCharts,rects:original.mobileRects,layouts:selectLayouts(original.layouts),east:{...original.east,layouts:selectLayouts(original.east.layouts)}}:original;
 const decodeBudget=(options.mobile||mobileAtlas?48:original?.qualityBake?160:48)*1024*1024;
 const enabled={value:0},compatible={value:0},atlas={value:null},cutawayFill={value:0},attached=new WeakSet(),furniture=[],cutMeshes=[],images=new Map(),envCache=new Map();
 const stats={enabled:false,ready:false,layout:null,time:null,side:'west',reason:'initializing',atlasSize:data?.atlasSize||0,states:data?.states.length||0,architectureMeshes:0,furnitureMeshes:0,matchedVertices:0,decodedImages:0,decodeCacheBytes:0,updates:0,reflectionBakes:0,error:null,composeMs:0};
 let texture=null,stamp='',request=0,dirty=true,active=null,reflectionRevision=0;
 function decode(spec){if(images.has(spec.file))return images.get(spec.file);const task=(async()=>{const image=new Image();image.src=window.houseResources?await houseResources.imageURL(spec.image):spec.image;try{await image.decode();}catch(error){images.delete(spec.file);window.houseBoot?.resourceError?.('光照资源下载未完成，请检查网络后重新加载。');throw error;}const planes=spec.imageEncoding==='rgb16-planes-v1';if(spec.imageEncoding&&!planes)throw Error('Unknown lightmap image encoding');const packed=spec.precision===16,width=packed?spec.width/2:spec.width,height=spec.height;if(planes&&(!packed||image.width!==width||image.height!==height*2)||!planes&&(image.width!==spec.width||image.height!==height))throw Error('Lightmap dimensions do not match its encoding');const c=document.createElement('canvas');c.width=image.width;c.height=image.height;const ctx=c.getContext('2d',{willReadFrequently:true});ctx.drawImage(image,0,0);const bytes=ctx.getImageData(0,0,c.width,c.height).data,values=new Float32Array(width*height*3);for(let y=0;y<height;y++)for(let x=0;x<width;x++){const from=(y*c.width+x*(packed&&!planes?2:1))*4,low=planes?((y+height)*width+x)*4:from+4,to=((height-1-y)*width+x)*3;for(let k=0;k<3;k++){const v=packed?(bytes[from+k]*256+bytes[low+k])/65535:bytes[from+k]/255;values[to+k]=spec.range===1?v:v*v*spec.range;}}stats.decodedImages++;stats.decodeCacheBytes+=values.byteLength;task.byteLength=values.byteLength;for(const [key,old] of images){if(stats.decodeCacheBytes<=decodeBudget)break;if(old.byteLength&&key!==spec.file){images.delete(key);stats.decodeCacheBytes-=old.byteLength;}}return values;})();images.set(spec.file,task);return task;}
 function bytes(s){const t=atob(s),b=new Uint8Array(t.length);for(let i=0;i<t.length;i++)b[i]=t.charCodeAt(i);return b;}
 function geometryKey(m){const matrix=root.matrixWorld.clone().invert().multiply(m.matrixWorld),normalMatrix=new THREE.Matrix3().getNormalMatrix(matrix),p=m.geometry.attributes.position,n=m.geometry.attributes.normal,v=new THREE.Vector3();let hash=2166136261;for(const [a,normal] of [[p,false],[n,true]])for(let i=0;i<a.count;i++){v.fromBufferAttribute(a,i);if(normal)v.applyMatrix3(normalMatrix).normalize();else v.applyMatrix4(matrix);for(const x of [v.x,v.y,v.z])hash=Math.imul(hash^Math.round(x*100000),16777619)>>>0;}return p.count+'-'+hash.toString(16).padStart(8,'0');}
 function wrap(m,kind){
  if(m.userData.houseStaticKind===kind)return m;const clone=m;clone.userData.houseStaticKind=kind;const base=clone.onBeforeCompile,key=clone.customProgramCacheKey;
  clone.onBeforeCompile=shader=>{base.call(clone,shader);shader.uniforms.houseStaticEnabled=enabled;shader.uniforms.houseCompatibleEnabled=compatible;shader.uniforms.houseCutawayFill=cutawayFill;
   shader.fragmentShader='uniform float houseStaticEnabled,houseCompatibleEnabled,houseCutawayFill;\n'+shader.fragmentShader;
   if(kind==='architecture'){
    shader.uniforms.houseStaticAtlas=atlas;shader.vertexShader='attribute vec2 houseStaticUV,houseStaticCapUV;attribute float houseStaticCap;varying highp vec2 houseStaticVUV,houseStaticCapVUV;varying float houseStaticVCap;\n'+shader.vertexShader;shader.vertexShader=shader.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\nhouseStaticVUV=houseStaticUV;houseStaticCapVUV=houseStaticCapUV;houseStaticVCap=houseStaticCap;');shader.fragmentShader='varying highp vec2 houseStaticVUV,houseStaticCapVUV;varying float houseStaticVCap;uniform highp sampler2D houseStaticAtlas;\n'+shader.fragmentShader;
    shader.fragmentShader=shader.fragmentShader.replace('#include <lights_fragment_end>',`if(houseStaticEnabled>0.5||houseCompatibleEnabled>0.5){vec4 bakedStatic=texture2D(houseStaticAtlas,vec2(houseStaticVUV.x,houseStaticVUV.y*.5));vec3 lowStatic=texture2D(houseStaticAtlas,vec2(houseStaticVUV.x,houseStaticVUV.y*.5+.5)).rgb;vec3 encodedStatic=bakedStatic.rgb*.9961089494+lowStatic*.0038910506;vec3 staticLight=encodedStatic*encodedStatic*8.0;
     if(houseStaticVCap>0.5){vec3 capHi=texture2D(houseStaticAtlas,vec2(houseStaticCapVUV.x,houseStaticCapVUV.y*.5)).rgb;vec3 capLo=texture2D(houseStaticAtlas,vec2(houseStaticCapVUV.x,houseStaticCapVUV.y*.5+.5)).rgb;vec3 capValue=capHi*.9961089494+capLo*.0038910506;staticLight=(staticLight+capValue*capValue*8.0)*.5;}
     float reveal=1.0-smoothstep(.004,.035,max(max(staticLight.r,staticLight.g),staticLight.b));staticLight+=houseCutawayFill*reveal*vec3(.90,.94,1.0);
     irradiance=PI*(staticLight+vec3(.004)*bakedStatic.a);
     if(houseCompatibleEnabled>0.5){vec3 solar=texture2D(houseSunMap,vUv2).rgb;vec3 bounce=texture2D(houseSunBounceMap,vUv2).rgb;irradiance+=PI*houseSunGain*houseSunColor*(dot(solar,houseSunWeights)*houseDoorVisibility()+1.5*dot(bounce*bounce,houseSunWeights));}}
     #include <lights_fragment_end>`);
    shader.fragmentShader=shader.fragmentShader.replace('#include <aomap_fragment>','#include <aomap_fragment>\nif(houseStaticEnabled>0.5)reflectedLight.indirectSpecular*=mix(1.0,texture2D(houseStaticAtlas,vec2(houseStaticVUV.x,houseStaticVUV.y*.5)).a,.45);');
   }else{
    shader.vertexShader='attribute vec3 houseStaticLight;varying highp vec3 houseStaticVertexLight;\n'+shader.vertexShader;shader.vertexShader=shader.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\nhouseStaticVertexLight=houseStaticLight;');shader.fragmentShader='varying highp vec3 houseStaticVertexLight;\n'+shader.fragmentShader;
    shader.fragmentShader=shader.fragmentShader.replace('#include <color_fragment>','#include <color_fragment>\n#ifdef USE_COLOR\nif(houseStaticEnabled>0.5)diffuseColor.rgb/=max(vColor,vec3(.2));\n#endif');
    shader.fragmentShader=shader.fragmentShader.replace('#include <lights_fragment_end>','if(houseStaticEnabled>0.5||houseCompatibleEnabled>0.5)irradiance=PI*(houseStaticVertexLight+houseCutawayFill*(1.0-smoothstep(.004,.035,max(max(houseStaticVertexLight.r,houseStaticVertexLight.g),houseStaticVertexLight.b)))*vec3(.90,.94,1.0));\n#include <lights_fragment_end>\nif(houseStaticEnabled>0.5){reflectedLight.directDiffuse=vec3(0.0);reflectedLight.directSpecular=vec3(0.0);}');
   }
  };clone.customProgramCacheKey=()=>key.call(clone)+'-cycles-static-v2-rgb16-'+kind;clone.needsUpdate=true;return clone;
 }
 function atlasUV(id,u,v){const charts=data.charts?.[id];if(!charts){const r=data.rects[id];return [(r[0]+u*r[2])/data.atlasSize,(r[1]+v*r[3])/data.atlasSize];}const map=window.HOUSE_BAKED_LIGHTING.maps.find(m=>m.id===id),px=u*map.width,py=v*map.height;let best=charts[0],distance=Infinity;for(const c of charts){const [x,y,w,h]=c.source,dx=Math.max(x+.5-px,0,px-(x+w-.5)),dy=Math.max(y+.5-py,0,py-(y+h-.5)),d=dx*dx+dy*dy;if(d<distance){distance=d;best=c;}}const [x,y,w,h]=best.source,[rx,ry,rw,rh]=best.rect,a=Math.max(0,Math.min(1,(px-x-.5)/Math.max(1,w-1))),b=Math.max(0,Math.min(1,(py-y-.5)/Math.max(1,h-1)));return [(rx+.5+a*(rw-1))/data.atlasSize,(ry+.5+b*(rh-1))/data.atlasSize];}
 function attach(){root.updateMatrixWorld(true);const decor=root.children.find(g=>g.name==='家装预设 A');root.traverse(m=>{if(!m.isMesh||attached.has(m))return;let isDecor=false;for(let a=m.parent;a;a=a.parent)if(a===decor)isDecor=true;
   const rect=data.rects[m.userData.bakeId],g=m.geometry,materials=Array.isArray(m.material)?m.material:[m.material];
   if(rect&&g.attributes.uv2){const old=g.attributes.uv2,uv=new Float32Array(old.count*2);for(let i=0;i<old.count;i++){const a=atlasUV(m.userData.bakeId,old.getX(i),old.getY(i));uv[i*2]=a[0];uv[i*2+1]=a[1];}g.setAttribute('houseStaticUV',new THREE.BufferAttribute(uv,2));m.material=Array.isArray(m.material)?materials.map(mat=>wrap(mat,'architecture')):wrap(m.material,'architecture');stats.architectureMeshes++;attached.add(m);
    g.setAttribute('houseStaticCapUV',g.attributes.houseStaticUV.clone());g.setAttribute('houseStaticCap',new THREE.BufferAttribute(new Float32Array(g.attributes.position.count),1));if(Number.isFinite(m.userData.lo)&&m.userData.hi>m.userData.lo&&window.HOUSE_BAKED_LIGHTING.maps.find(v=>v.id===m.userData.bakeId)?.rects?.length===6)cutMeshes.push({mesh:m,original:uv.slice(),scale:NaN});
   }else if(isDecor&&g.attributes.normal&&materials.every(m=>m.isMeshStandardMaterial&&!m.transparent)){
    const key=geometryKey(m),record=(options.mobile?original.layouts.a.mobileMeshes:original.layouts.a.meshes)[key];if(!record)return;const indices=new Uint32Array(bytes(record.indices).buffer);if(indices.length!==g.attributes.position.count){stats.error='Furniture bake vertex count mismatch';return;}const values=new Float32Array(indices.length*3);g.setAttribute('houseStaticLight',new THREE.BufferAttribute(values,3));m.material=wrap(m.material,'furniture');furniture.push({mesh:m,indices,values});stats.furnitureMeshes++;stats.matchedVertices+=indices.length;attached.add(m);
   }
  });}
 function cutMapping(){for(const entry of cutMeshes){const m=entry.mesh,g=m.geometry;if(entry.scale===m.scale.y)continue;entry.scale=m.scale.y;const uv=g.attributes.houseStaticUV,second=g.attributes.houseStaticCapUV,cap=g.attributes.houseStaticCap,p=g.attributes.position,n=g.attributes.normal,map=window.HOUSE_BAKED_LIGHTING.maps.find(v=>v.id===m.userData.bakeId),height=m.userData.hi-m.userData.lo;g.computeBoundingBox();const box=g.boundingBox,w=box.max.x-box.min.x,d=box.max.z-box.min.z;
   const sample=(face,u,v)=>{const r=map.rects[face];return atlasUV(m.userData.bakeId,(r[0]+.5+Math.max(0,Math.min(1,u))*(r[2]-1))/map.width,(r[1]+.5+Math.max(0,Math.min(1,v))*(r[3]-1))/map.height);};
   for(let i=0;i<p.count;i++){uv.setXY(i,entry.original[i*2],entry.original[i*2+1]);second.setXY(i,entry.original[i*2],entry.original[i*2+1]);cap.setX(i,0);if(m.scale.y>=.999999||!map.rects)continue;const x=p.getX(i),y=p.getY(i),z=p.getZ(i),v=(y-box.min.y)*m.scale.y/height;let face,u;
    if(Math.abs(n.getY(i))<.5){face=n.getX(i)>.5?0:n.getX(i)<-.5?1:n.getZ(i)>.5?4:5;u=face===0?(box.max.z-z)/d:face===1?(z-box.min.z)/d:face===4?(x-box.min.x)/w:(box.max.x-x)/w;const a=sample(face,u,v);uv.setXY(i,...a);}
    else if(n.getY(i)>.5){const alongX=w>=d,first=alongX?4:0,last=alongX?5:1,u=alongX?(x-box.min.x)/w:(box.max.z-z)/d;uv.setXY(i,...sample(first,u,v));second.setXY(i,...sample(last,1-u,v));cap.setX(i,1);}
   }uv.needsUpdate=second.needsUpdate=cap.needsUpdate=true;
  }}
 function eastLayout(layout){const base=data.layouts[layout],east=data.east.layouts[layout];return {...base,atlas:{...base.atlas,...east.atlas},vertices:{...base.vertices,...east.vertices},mobileVertices:{...base.mobileVertices,...east.mobileVertices},reflections:Object.fromEntries(Object.entries(base.reflections).map(([id,v])=>[id,{...v,...east.reflections[id]}]))};}
 function weights(s){return {sky:s.sky,solar:s.sun,sunColor:s.sunColor,lamp:s.lamp};}
 async function sources(set,time,w){const [sky,sun,lamps,ao]=await Promise.all([w.sky?decode(set.sky):null,time==='night'||!w.solar?null:decode(set[time]),w.lamp?decode(set.lamps):null,set.ao?decode(set.ao):null]);return {sky,sun,lamps,ao};}
 function combine(source,w){const values=new Float32Array((source.sky||source.sun||source.lamps||source.ao).length);for(let i=0;i<values.length;i++)values[i]=(source.sky?source.sky[i]*w.sky:0)+(source.sun?source.sun[i]*w.solar*w.sunColor[i%3]:0)+(source.lamps?source.lamps[i]*w.lamp:0);return values;}
 async function compose(s,token,reason=null){const start=performance.now(),entry=s.side==='east'?eastLayout(s.layout):data.layouts[s.layout],w=weights(s);if(reason)w.solar=0;
  const initial=!reason&&s.time==='night'&&w.sky===.018&&w.lamp===.5&&mobileAtlas===!!options.mobile&&window.houseResources&&original.initialNight?.version===1;
  let pixels,vertexValues=null;
  if(initial){const packet=await houseResources.composed(original.initialNight.layouts[s.layout][options.mobile?'mobile':'high']),image=new Image(),uri=URL.createObjectURL(new Blob([packet.atlas],{type:'image/png'}));try{image.src=uri;await image.decode();if(image.width!==data.atlasSize||image.height!==data.atlasSize*3)throw Error('Initial lightmap dimensions mismatch');const canvas=document.createElement('canvas');canvas.width=image.width;canvas.height=image.height;const ctx=canvas.getContext('2d',{willReadFrequently:true});ctx.drawImage(image,0,0);const bytes=ctx.getImageData(0,0,image.width,image.height).data,count=data.atlasSize*data.atlasSize;pixels=new Uint8Array(count*8);for(let i=0;i<count;i++){for(let k=0;k<3;k++){pixels[i*4+k]=bytes[i*4+k];pixels[(i+count)*4+k]=bytes[(i+count)*4+k];}pixels[i*4+3]=pixels[(i+count)*4+3]=bytes[(i+count*2)*4];}vertexValues=s.layout==='a'?packet.vertices:null;stats.decodedImages++;}finally{URL.revokeObjectURL(uri);}stats.compositionSource='initial-night-v1';}
  else{const [a,v]=await Promise.all([sources(entry.atlas,s.time,w),s.layout==='a'?sources(options.mobile?entry.mobileVertices:entry.vertices,s.time,w):null]);if(token!==request)return;const combined=combine(a,w),count=data.atlasSize*data.atlasSize;pixels=new Uint8Array(count*8);for(let i=0;i<count;i++){for(let k=0;k<3;k++){const q=Math.round(Math.sqrt(Math.min(1,Math.max(0,combined[i*3+k])/8))*65535);pixels[i*4+k]=q>>>8;pixels[(i+count)*4+k]=q&255;}pixels[i*4+3]=pixels[(i+count)*4+3]=Math.round(a.ao[i*3]*255);}if(v){vertexValues=combine(v,w);for(let i=0;i<vertexValues.length;i++)vertexValues[i]=(vertexValues[i]+.004)*(.65+.35*v.ao[i-i%3]);}stats.compositionSource='independent authored bases';}
  if(token!==request)return;
  // Both byte planes filter independently; interpolation commutes with the
  // hi*256+lo reconstruction. Requires no float-texture extension in WebGL1.
  if(!texture){texture=new THREE.DataTexture(pixels,data.atlasSize,data.atlasSize*2,THREE.RGBAFormat,THREE.UnsignedByteType);texture.minFilter=texture.magFilter=THREE.LinearFilter;texture.encoding=THREE.LinearEncoding;texture.generateMipmaps=false;atlas.value=texture;}else texture.image.data=pixels;texture.needsUpdate=true;
  if(vertexValues){for(const part of furniture){for(let i=0;i<part.indices.length;i++){const sample=part.indices[i]*3;if(sample+2>=vertexValues.length)throw Error('Initial furniture samples out of range');for(let k=0;k<3;k++)part.values[i*3+k]=vertexValues[sample+k];}part.mesh.geometry.attributes.houseStaticLight.needsUpdate=true;}}
  if(reason)window.houseFallbackLighting?.apply(s);
  active={...s,w,revision:++reflectionRevision};stats.ready=true;stats.error=null;stats.layout=s.layout;stats.time=s.time;stats.side=s.side;stats.updates++;stats.composeMs=performance.now()-start;stats.reason=reason||'matched fixed state';enabled.value=reason?0:1;compatible.value=reason?1:0;stats.enabled=!reason;stats.compatible=!!reason;stats.transport=reason?'Cycles sky/lamp basis + live solar blockers and scene reflections':'authored fixed state';
  for(const {texture} of envCache.values())texture?.dispose();envCache.clear();options.invalidateReflections?.();
 }
 // Furniture visibility is a viewing aid. Keep the selected finish / lighting
 // preset when hiding it; only the decor preset switches to the bare bake.
 function current(mode){const s=options.state(),layout=s.layout==='a'?'a':'bare';return {...s,layout,mode,lights:$('showLights').checked,ceiling:$('showCeiling').checked};}
 function valid(s){if(s.mode==='plan')return 'plan view';if(s.mode==='walk'&&!s.ceiling)return 'ceiling hidden';if(JSON.stringify(s.doors)!==JSON.stringify(data.doorReference))return 'door configuration changed';if(JSON.stringify(s.finishes)!==JSON.stringify(data.layouts[s.layout].finishes))return 'surface finishes changed';return null;}
 function prepare(mode){
  if(!data)return;cutawayFill.value=mode==='orbit'&&options.isCutaway?.()!==false&&active?(active.w.sky*.035+active.w.lamp*.18):0;cutMapping();const quick=[mode,$('decorPreset').value,$('showLights').checked,$('showCeiling').checked,document.body.dataset.time,$('apartmentSide').value,$('lightPower').value,$('daylightGain').value,$('skyGain').value].join('|');
  if(!dirty&&stamp===quick)return;dirty=false;stamp=quick;const s=current(mode),reason=valid(s);
  if(reason==='plan view'){enabled.value=compatible.value=0;stats.enabled=stats.compatible=false;stats.reason=reason;request++;return;}
  if(reason&&window.houseFallbackLighting&&!window.houseFallbackLighting.ready(s)){
   stats.reason='loading fallback lighting';const token=++request;
   window.houseFallbackLighting.ensure(s).then(()=>{if(token===request)dirty=true;}).catch(error=>{if(token!==request)return;stats.error=error.message;window.houseBoot.resourceError(error.message);});return;
  }
  // Keep physically baked sky/lamp transport when doors, finishes or the view
  // ceiling change. Direct sun uses the current door segments; reflections use
  // the current scene. This is an approximation, never an authored-state match.
  attach();if(!stats.ready){enabled.value=compatible.value=0;stats.enabled=stats.compatible=false;}
  stats.reason='decoding fixed state';const token=++request;
  compose(s,token,reason).catch(e=>{if(token!==request)return;stats.error=e.message;stats.reason='legacy lighting fallback';enabled.value=compatible.value=0;stats.enabled=stats.compatible=false;if(!stats.ready)window.houseBoot.resourceError(e.message);});
 }
 async function reflection(room){if(!active||!stats.enabled)return null;const id=active.revision+'-'+room;const cached=envCache.get(id);if(cached)return cached.promise||cached.texture;const snapshot=active,entry=(snapshot.side==='east'?eastLayout(snapshot.layout):data.layouts[snapshot.layout]).reflections[room];if(!entry)return null;
  const promise=(async()=>{const src=await sources(entry,snapshot.time,snapshot.w),values=combine(src,snapshot.w);if(active?.revision!==snapshot.revision)return null;const pixels=new Uint8Array(values.length/3*4);for(let i=0;i<values.length/3;i++){const r=values[i*3],g=values[i*3+1],b=values[i*3+2],maximum=Math.max(r,g,b);if(maximum<1e-10)continue;const e=Math.ceil(Math.log2(maximum)),scale=255/Math.pow(2,e);pixels[i*4]=Math.min(255,Math.round(r*scale));pixels[i*4+1]=Math.min(255,Math.round(g*scale));pixels[i*4+2]=Math.min(255,Math.round(b*scale));pixels[i*4+3]=e+128;}const texture=new THREE.DataTexture(pixels,(entry.sky||entry[snapshot.time]||entry.lamps).width/((entry.sky||entry[snapshot.time]||entry.lamps).precision===16?2:1),(entry.sky||entry[snapshot.time]||entry.lamps).height,THREE.RGBAFormat,THREE.UnsignedByteType);texture.encoding=THREE.RGBEEncoding;texture.mapping=THREE.EquirectangularReflectionMapping;texture.minFilter=texture.magFilter=THREE.NearestFilter;texture.generateMipmaps=false;texture.needsUpdate=true;stats.reflectionTextureSize=[texture.image.width,texture.image.height];stats.reflectionBakes++;envCache.set(id,{texture});return texture;})();envCache.set(id,{promise});return promise;
 }
 for(const event of ['input','change'])document.addEventListener(event,e=>{if(e.target.matches('#showFurniture'))return;if(e.target.matches('#showLights')||e.target.closest('#sidebar'))dirty=true;});document.addEventListener('click',e=>{if(e.target.closest('button[data-time],[data-door],#openAllDoors,#closeAllDoors,#decorShortcut,#resetFinishes'))dirty=true;});renderer.domElement.addEventListener('webglcontextrestored',()=>{dirty=true;request++;});
 return {prepare,reflection, get revision(){return reflectionRevision},get active(){return stats.enabled},invalidate(){dirty=true;},get diagnostics(){return {...stats,cutawaySupplement:cutawayFill.value,cutawayScope:cutawayFill.value?'display-only adjacent-face remap and low-irradiance sky/lamp fill; not a new transport bake':'disabled',irradianceBits:16,decodeCacheBudget:decodeBudget,qualityProfile:original?.qualityBake?.profile?.id||'cycles-v1',atlasProfile:mobileAtlas?'mobile':'desktop',reflectionBits:original?.qualityBake?.profile?.reflectionPrecision||8,atlasTextureSize:texture?[texture.image.width,texture.image.height]:null,engine:data?.engine||null,samples:data?.samples,bounces:data?.bounces,scope:'Fixed default doors and authored material palettes; diffuse transport + full-scene AO + room reflection bases',runtimePathTracing:false};}};
}

/* Measure the displayed WebGL scene, not the UI. Bounded EV adaptation keeps
   motion, lamp changes and asynchronous bake/probe swaps free of exposure jumps. */
function createHouseAutoExposure({renderer,source}){
 const width=32,height=18,pixels=new Uint8Array(width*height*4);
 const target=new THREE.WebGLRenderTarget(width,height,{minFilter:THREE.LinearFilter,magFilter:THREE.LinearFilter,depthBuffer:false,stencilBuffer:false});
 target.texture.encoding=THREE.LinearEncoding;target.texture.generateMipmaps=false;
 const scene=new THREE.Scene(),camera=new THREE.OrthographicCamera(-1,1,1,-1,0,1);
 const material=new THREE.ShaderMaterial({uniforms:{source:{value:source.texture},meterRect:{value:new THREE.Vector4(0,0,1,1)}},depthTest:false,depthWrite:false,toneMapped:false,
  vertexShader:'varying vec2 uvMeter;void main(){uvMeter=uv;gl_Position=vec4(position.xy,0.0,1.0);}',
  fragmentShader:'varying vec2 uvMeter;uniform sampler2D source;uniform vec4 meterRect;void main(){gl_FragColor=vec4(texture2D(source,mix(meterRect.xy,meterRect.zw,uvMeter)).rgb,1.0);}'});
 scene.add(new THREE.Mesh(new THREE.PlaneGeometry(2,2),material));
 const stats={enabled:false,mode:'plan',status:'plan view',samples:0,meter:null,target:.53,exposure:renderer.toneMappingExposure,targetExposure:renderer.toneMappingExposure,settled:false,error:null,meterSize:[width,height],intervalMs:250,maxBrightenEVPerSecond:.42,maxDarkenEVPerSecond:.65};
 let active=false,lastFrame=0,lastSample=0,readySince=0,filtered=null,desired=renderer.toneMappingExposure,signature='',time='night',view='walk',timeTransition=null;
 // A deliberate time change can move the scene by several stops. Adapt sooner
 // and faster for this short transition; camera motion keeps the original pace.
 function beginTimeTransition(next){if(!active||next===time)return;timeTransition={from:time,to:next,readyAt:0};desired=renderer.toneMappingExposure;filtered=null;lastSample=0;readySince=0;stats.settled=false;}
 const clamp=(v,a,b)=>Math.max(a,Math.min(b,v)),bounds=()=>view==='orbit'?(time==='night'?[.30,1.55]:time==='noon'?[.30,1.6]:[.30,2.4]):time==='night'?[.30,1.35]:time==='noon'?[.30,1.8]:[.30,2.7];
 function configure(enabled,baseline,preset,mode='walk'){
  if(enabled&&!active){renderer.toneMappingExposure=baseline;desired=baseline;filtered=null;readySince=0;lastSample=0;}
  if(!enabled){renderer.toneMappingExposure=baseline;desired=baseline;timeTransition=null;}
  active=enabled;time=preset;view=mode;stats.mode=mode;stats.target=mode==='orbit'?.46:.53;stats.enabled=enabled;stats.exposure=renderer.toneMappingExposure;stats.targetExposure=desired;
  if(!enabled){stats.status='plan view';stats.settled=false;}
 }
 function update(now,ready,state,region=null){
  // captureImage can render again in the same frame; wall-clock time prevents
  // screenshots and slow background tabs from accelerating eye adaptation.
  const dt=lastFrame?clamp((now-lastFrame)/1000,0,.05):0;lastFrame=now;
  if(!active)return;
  if(state!==signature){signature=state;readySince=0;filtered=null;stats.settled=false;}
  if(!ready){readySince=0;stats.status='waiting for lighting';stats.settled=false;return;}
  if(!readySince)readySince=now;
  const changing=!!timeTransition;
  if(changing&&!timeTransition.readyAt)timeTransition.readyAt=now;
  if(now-readySince<(changing?60:450)){stats.status='waiting for stable lighting';return;}
  if(now-lastSample>=(changing?100:stats.intervalMs)){
   const saved=renderer.getRenderTarget();
   try{
    material.uniforms.meterRect.value.fromArray(region||[0,0,1,1]);stats.meterRect=region?region.slice():[0,0,1,1];
    renderer.setRenderTarget(target);renderer.render(scene,camera);renderer.readRenderTargetPixels(target,0,0,width,height,pixels);
    const histogram=new Float32Array(256);let total=0;
    for(let y=1;y<height-1;y++)for(let x=1;x<width-1;x++){
     const i=(y*width+x)*4,luma=(.2126*pixels[i]+.7152*pixels[i+1]+.0722*pixels[i+2])/255;
     const nx=(x+.5)/width-.5,ny=(y+.5)/height-.5,weight=.35+Math.exp(-8*(nx*nx+ny*ny));
     histogram[Math.min(255,Math.floor(luma*255))]+=weight;total+=weight;
    }
    // Trim dark silhouettes and bright windows/luminaires. The remaining
    // central midtones guide exposure without letting the sky darken a room.
    let cumulative=0,sum=0,weight=0;
    for(let i=0;i<256;i++){const next=cumulative+histogram[i],w=Math.max(0,Math.min(next,total*.80)-Math.max(cumulative,total*.18));sum+=w*i/255;weight+=w;cumulative=next;}
    const measured=sum/Math.max(weight,1e-6),alpha=1-Math.exp(-Math.min(1,(now-lastSample)/1000)/(changing?.20:.65));
    filtered=filtered===null?measured:filtered+(measured-filtered)*alpha;
    const error=Math.log2(stats.target/Math.max(.035,filtered))*1.65;
    const [min,max]=bounds();desired=clamp(renderer.toneMappingExposure*Math.pow(2,Math.abs(error)<.045?0:error),min,max);
    stats.meter=measured;stats.filteredMeter=filtered;stats.samples++;stats.error=null;lastSample=now;
   }catch(error){stats.error=error.message;stats.status='meter fallback';desired=renderer.toneMappingExposure;}
   finally{renderer.setRenderTarget(saved);}
  }
  const ev=Math.log2(renderer.toneMappingExposure),delta=Math.log2(desired)-ev;
  const speed=changing?(delta>0?1.15:1.35):delta>0?stats.maxBrightenEVPerSecond:stats.maxDarkenEVPerSecond;
  const step=clamp(delta*(1-Math.exp(-dt/(changing?.35:1.05))),-speed*dt,speed*dt);
  renderer.toneMappingExposure=Math.pow(2,ev+step);
  const [minimum,maximum]=bounds();
  stats.exposure=renderer.toneMappingExposure;stats.targetExposure=desired;stats.settled=Math.abs(delta)<.055&&stats.exposure>=minimum*.999&&stats.exposure<=maximum*1.001;
  stats.status=stats.error?'meter fallback':stats.settled?'settled':'adapting';
  if(timeTransition&&(now-timeTransition.readyAt>4000||stats.settled&&now-timeTransition.readyAt>1100))timeTransition=null;
 }
 return {configure,update,beginTimeTransition,get timeTransitionActive(){return !!timeTransition},get diagnostics(){return {...stats,limits:bounds(),timeTransition:timeTransition?{...timeTransition}:null,timeChangePolicy:{stableDelayMs:60,intervalMs:100,maxBrightenEVPerSecond:1.15,maxDarkenEVPerSecond:1.35,maxDurationMs:4000},policy:'center-weighted trimmed scene luminance; bounded smooth EV adaptation'};}};
}

/* Reference-A mesh assets authored offline in Blender. No network dependency. */
function createHouseRebuildAssets(renderer){
 const mobile=matchMedia('(pointer:coarse)').matches||navigator.maxTouchPoints>0||/MicroMessenger/i.test(navigator.userAgent)||innerWidth<760;
 const data=window.HOUSE_REBUILD_MODELS,textureData=window.HOUSE_REBUILD_MATERIALS,textures=new Map(),imageCache=new Map(),geometry=new Map();let texturesReady=0,texturesExpected=0;
 function bytes(base64){const text=atob(base64),out=new Uint8Array(text.length);for(let i=0;i<text.length;i++)out[i]=text.charCodeAt(i);return out;}
 function maps(name){if(window.houseResources&&!window.houseBoot.ready&&!window.houseResources.diagnostics.decorReady)return null;if(textures.has(name))return textures.get(name);const set=textureData.textures[name]?.[mobile?'mobile':'desktop'];if(!set)return null;const result={};for(const key of ['color','normal','roughness']){const cacheKey=set[key]+(key==='color'?'-srgb':'-linear');let t=imageCache.get(cacheKey);if(!t){texturesExpected++;t=new THREE.TextureLoader().load(textureData.images[set[key]],()=>texturesReady++);t.encoding=key==='color'?THREE.sRGBEncoding:THREE.LinearEncoding;t.wrapS=t.wrapT=THREE.RepeatWrapping;t.anisotropy=Math.min(renderer.capabilities.getMaxAnisotropy(),mobile?4:8);imageCache.set(cacheKey,t);}result[key]=t;}textures.set(name,result);return result;}
 function decode(model){if(geometry.has(model))return geometry.get(model);const entries=data.models[model]?.[mobile?'mobile':'high'];if(!entries)return null;const meshes=entries.map(entry=>{const q=new Uint16Array(bytes(entry.position).buffer),n=new Int8Array(bytes(entry.normal).buffer),p=new Float32Array(q.length),normals=new Float32Array(n.length),ao=bytes(entry.ao),colors=new Float32Array(q.length);for(let i=0;i<q.length;i++){p[i]=entry.min[i%3]+q[i]/65535*entry.size[i%3];normals[i]=n[i]/127;colors[i]=ao[Math.floor(i/3)]/255;}const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.BufferAttribute(p,3));g.setAttribute('normal',new THREE.BufferAttribute(normals,3));g.setAttribute('color',new THREE.BufferAttribute(colors,3));const quv=new Uint16Array(bytes(entry.uv).buffer),uv=new Float32Array(quv.length);for(let i=0;i<quv.length;i++)uv[i]=entry.uvMin[i%2]+quv[i]/65535*entry.uvSize[i%2];g.setAttribute('uv',new THREE.BufferAttribute(uv,2));g.setIndex(new THREE.BufferAttribute(new Uint16Array(bytes(entry.index).buffer),1));g.computeBoundingSphere();return {geometry:g,material:entry.material};});geometry.set(model,meshes);return meshes;}
 function add(model,parent,material,position=[0,0,0],rotation=0){const parts=decode(model);if(!parts)return null;const group=new THREE.Group();group.position.fromArray(position);group.rotation.y=rotation;group.name='Rebuilt '+model;parent.add(group);const result=[];for(let i=0;i<parts.length;i++){const part=parts[i],mesh=new THREE.Mesh(part.geometry,material(part.material));mesh.name=model+' / '+part.material;mesh.userData.houseParts=data.models[model][mobile?'mobile':'high'][i].parts;mesh.castShadow=mesh.receiveShadow=true;group.add(mesh);result.push(mesh);}return result;}
 return {maps,add,get diagnostics(){return {source:'Blender 5.3 authored master + metric UV + high/mobile geometry LOD',lod:mobile?'mobile':'high',models:[...geometry.keys()],texturesReady,texturesExpected,textureSets:[...textures.keys()],modelBudgets:data.quality};}};
}

/* Outdoor model from G01; surrounding massing and skyline keep their source limits. */
function createHouseEnvironment(options){
 const scene=options.scene,renderer=options.renderer,ground=options.ground,data=window.HOUSE_SITE_ENVIRONMENT;
 const group=new THREE.Group();group.name='phmt-site-context';scene.add(group);
 const skyPalettes={morning:{zenith:'#6d9dcc',horizon:'#f6c8a8',cloud:'#ffe4d2',glow:'#ffb18b',rose:'#eaa9bb',twilight:.85},noon:{zenith:'#347fc6',horizon:'#b2d7f1',cloud:'#f7fbff',glow:'#ffe7b0',rose:'#f7fbff',twilight:0},dusk:{zenith:'#595e9c',horizon:'#f1b085',cloud:'#f3c1ae',glow:'#ff9c6c',rose:'#d995bb',twilight:1}};
 const skyUniforms={zenith:{value:new THREE.Color()},horizon:{value:new THREE.Color()},cloudColor:{value:new THREE.Color()},glowColor:{value:new THREE.Color()},roseColor:{value:new THREE.Color()},twilight:{value:0},sunDir:{value:new THREE.Vector3()},night:{value:0},clock:{value:0},clouds:{value:1},contextEnabled:{value:1},contextPanorama:{value:null},contextLights:{value:null},eyeAltitude:{value:52.5}};
 const skyMaterial=new THREE.ShaderMaterial({side:THREE.BackSide,depthWrite:false,toneMapped:false,uniforms:skyUniforms,
  vertexShader:'varying vec3 direction;void main(){direction=position;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.0);}',
  fragmentShader:`varying vec3 direction;uniform vec3 zenith,horizon,cloudColor,glowColor,roseColor,sunDir;uniform float twilight,night,clock,clouds,contextEnabled,eyeAltitude;uniform sampler2D contextPanorama,contextLights;
float hash(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);}
float noise(vec2 p){vec2 a=floor(p),b=fract(p);b=b*b*(3.0-2.0*b);return mix(mix(hash(a),hash(a+vec2(1.0,0.0)),b.x),mix(hash(a+vec2(0.0,1.0)),hash(a+1.0),b.x),b.y);}
float fbm(vec2 p){return noise(p)*0.57+noise(p*2.03+8.1)*0.28+noise(p*4.07)*0.15;}
void main(){vec3 d=normalize(direction);float h=max(d.y,0.0);vec3 color=mix(horizon,zenith,pow(h,0.45));
float towardSun=pow(max(dot(d.xz/max(length(d.xz),.0001),sunDir.xz/max(length(sunDir.xz),.0001))*.5+.5,0.0),3.0);
float warmBand=exp(-pow((h-.075)/.22,2.0))*twilight;
color=mix(color,glowColor,warmBand*(.18+.38*towardSun));
color=mix(color,roseColor,exp(-pow((h-.27)/.19,2.0))*twilight*.22);
vec2 uv=d.xz/(0.24+h)*1.8+vec2(clock*0.003,clock*0.001);
float cloudNoise=fbm(uv)+.10*fbm(uv*2.8+12.0);
float cloud=smoothstep(0.46,0.77,cloudNoise)*smoothstep(-0.02,0.15,d.y)*clouds;
float wisps=smoothstep(.53,.72,fbm(uv*vec2(.52,2.4)+6.8))*exp(-pow((h-.24)/.20,2.0))*twilight*clouds;
vec3 cloudLight=mix(cloudColor,roseColor,twilight*(.18+.22*h));cloudLight=mix(cloudLight,glowColor,warmBand*towardSun*.48);
color=mix(color,cloudLight,max(cloud*(.84-night*.36),wisps*.43));
float s=max(dot(d,sunDir),0.0);color+=vec3(1.0,0.64,0.28)*pow(s,55.0)*(1.0-night)*0.19;color=mix(color,vec3(1.0,0.91,0.69),smoothstep(0.99975,0.99994,s)*(1.0-night));
vec3 moon=normalize(vec3(-0.42,0.57,-0.7));float m=max(dot(d,moon),0.0);color+=vec3(0.25,0.34,0.5)*pow(m,95.0)*night*0.3;color=mix(color,vec3(0.8,0.86,0.91),smoothstep(0.9997,0.99995,m)*night);
vec2 starUv=vec2(atan(d.z,d.x),asin(d.y))*260.0;vec2 cell=floor(starUv);float star=step(0.997,hash(cell))*(1.0-smoothstep(0.05,0.21,length(fract(starUv)-0.5)));color+=star*pow(night,4.0)*smoothstep(0.03,0.25,d.y)*(1.0-cloud)*vec3(0.7,0.8,1.0);
// Fixed geographic directions, with altitude correction as the viewer changes floors.
float east=d.x*0.984807753-d.z*0.173648178,north=-d.x*0.173648178-d.z*0.984807753;
float u=fract(atan(east,north)/6.283185307+0.5),altitude=d.y/max(length(d.xz),0.0001)*1200.0+eyeAltitude;
float v=clamp((altitude+120.0)/420.0,0.001,0.999);vec4 urban=texture2D(contextPanorama,vec2(u,v));
float mask=urban.a*contextEnabled*(1.0-smoothstep(297.0,300.0,altitude))*(1.0-smoothstep(160.0,300.0,eyeAltitude));
vec3 urbanLinear=pow(max(urban.rgb,vec3(0.0)),vec3(2.2));
vec3 distant=mix(mix(urbanLinear,horizon,0.28),urbanLinear*0.10+horizon*0.40,night);
distant+=pow(texture2D(contextLights,vec2(u,v)).rgb,vec3(2.2))*night*0.36;
color=mix(color,distant,mask);gl_FragColor=vec4(color,1.0);
#include <encodings_fragment>
}`});
 const sky=new THREE.Mesh(new THREE.SphereGeometry(420,32,16),skyMaterial);sky.frustumCulled=false;sky.renderOrder=-100;scene.add(sky);

 const siteContext=createHouseSiteContext({renderer,data,group,mobile:options.mobile});
 // A repeat-wrapped, seam-safe elevation panorama on the 420m sky sphere.
 // This is a reference-led synthesized skyline, not a stretched aerial photograph.
 const [width,height]=data.horizon.panoramaSize.map(n=>options.mobile?n/2:n),canvas=document.createElement('canvas'),lights=document.createElement('canvas');canvas.width=lights.width=width;canvas.height=lights.height=height;
 const c=canvas.getContext('2d'),e=lights.getContext('2d');e.fillStyle='#000';e.fillRect(0,0,width,height);
 const y=alt=>(300-alt)/420*height,bearing=deg=>(deg+180)/360*width;
 c.fillStyle='#8d9d95';c.fillRect(0,y(0),width,height-y(0));
 for(let layer=0;layer<3;layer++){c.fillStyle=['#a7b6b7','#95aaa7','#829b92'][layer];c.beginPath();c.moveTo(0,height);for(let i=0;i<=width;i++){const angle=i/width*360-180;let h=0;for(const m of data.horizon.mountains){const delta=((angle-m.bearing+540)%360)-180;h+=m.height*(1-layer*.21)*Math.exp(-delta*delta/(m.width*m.width*.44));}h*=.78+.11*Math.sin(angle*Math.PI/180*7+layer)+.06*Math.sin(angle*Math.PI/180*19);c.lineTo(i,y(h));}c.lineTo(width,height);c.closePath();c.fill();}
 let seed=116813;function random(){seed=(seed*1664525+1013904223)>>>0;return seed/4294967296;}
 for(const band of data.horizon.cityBands){for(let n=0;n<38;n++){const angle=band.bearing+(random()-.5)*band.width,x=bearing(angle),w=3+random()*8,h=band.height*(.26+random()*.75),top=y(h),bottom=y(0);c.fillStyle=['#849994','#8fa39f','#9bafaa'][n%3];for(const shift of [-width,0,width]){c.fillRect(x+shift,top,w,bottom-top);c.fillStyle='rgba(62,85,88,.22)';c.fillRect(x+shift+1,top+2,1,bottom-top-2);for(let yy=top+4;yy<bottom-2;yy+=5)for(let xx=1;xx<w-1;xx+=3){c.fillStyle='#607e82';c.fillRect(x+shift+xx,yy,1,2);if(random()>.82){e.fillStyle=random()>.5?'#d7b47d':'#9cb6bd';e.fillRect(x+shift+xx,yy,1,2);}}}}}
 const panorama=new THREE.CanvasTexture(canvas),emissive=new THREE.CanvasTexture(lights);for(const texture of [panorama,emissive]){texture.wrapS=THREE.RepeatWrapping;texture.wrapT=THREE.ClampToEdgeWrapping;texture.minFilter=THREE.LinearFilter;texture.magFilter=THREE.LinearFilter;texture.generateMipmaps=false;texture.encoding=THREE.LinearEncoding;}
 skyUniforms.contextPanorama.value=panorama;skyUniforms.contextLights.value=emissive;
 ground.scale.set(10,1,10);ground.receiveShadow=false;
 let preset=null,view='orbit',floorLevel=18,storeyHeight=3,elevation=51;
 const color=hex=>new THREE.Color(hex).convertSRGBToLinear();
 function setElevation(floor,height){floorLevel=floor;storeyHeight=height;elevation=(floor-1)*height;siteContext.setElevation(floor,height);ground.position.y=-.32-elevation;}
 function update(p,mode){preset=p;view=mode;const plan=mode==='plan',context=document.getElementById('showContext').checked;sky.visible=!plan;group.visible=!plan&&context;skyUniforms.contextEnabled.value=context?1:0;
  // The mapped ground and its outer ring own the terrain when context is on.
  // Keep the legacy platform only for the plan / context-off fallback.
  ground.visible=plan||!context;
  scene.background=new THREE.Color(plan?'#edf2ef':p.horizon);scene.fog=plan?null:new THREE.FogExp2(color(p.fog),p.id==='night'?.0018:.00125);
  const palette=skyPalettes[p.id];ground.material.color.copy(color(plan?'#e7ecea':'#a0ad98'));skyUniforms.zenith.value.copy(color(palette?.zenith||p.zenith));skyUniforms.horizon.value.copy(color(palette?.horizon||p.horizon));skyUniforms.cloudColor.value.copy(color(palette?.cloud||p.cloud));skyUniforms.glowColor.value.copy(color(palette?.glow||p.horizon));skyUniforms.roseColor.value.copy(color(palette?.rose||p.cloud));skyUniforms.twilight.value=palette?.twilight||0;skyUniforms.sunDir.value.fromArray(p.direction);skyUniforms.night.value=p.night;skyUniforms.clouds.value=document.getElementById('showClouds').checked?1:0;siteContext.update(p,mode);
 }
 function tick(time,camera){sky.position.copy(camera.position);skyUniforms.clock.value=time/1000;skyUniforms.eyeAltitude.value=elevation+camera.position.y;}
 return {update,tick,setElevation,setSide:side=>siteContext.setSide(side),setLocation:id=>siteContext.setLocation(id),setOverview:value=>siteContext.setOverview(value),get bounds(){return siteContext.bounds;},localPoint:(...args)=>siteContext.localPoint(...args),get diagnostics(){return {...siteContext.diagnostics,visible:group.visible,sky:sky.visible,clouds:skyUniforms.clouds.value,preset:preset&&preset.id,floor:floorLevel,storeyHeight,elevation,contextOffset:group.position.y,groundHeight:ground.position.y,panorama:{radius:420,size:[width,height],projectionRadius:1200,eyeAltitude:skyUniforms.eyeAltitude.value,enabled:skyUniforms.contextEnabled.value===1,realPhoto:false,source:'P01 directional city/mountain synthesis',seamWrapped:true},texturesReady:2};}};
}

/* Metric host facade for B/C. Every repeated opening comes from the same plan
   as the live apartment; world registration is separate from its baked root. */
function createHouseApartmentEnvelope({profile,parent,floors,storey,floor,boxes,planes,addGeometry,materials}){
 const {wall,frame,glass,slab,door}=materials,upper=new THREE.Group(),current=new THREE.Group();parent.add(upper,current);
 const stages=[{group:parent,rows:[],flats:[]},{group:current,rows:[],flats:[]},{group:upper,rows:[],flats:[]}],openings=[],unitBounds=[],sectionBatches=[];
 const at=(unit,p)=>{const kit=profile.kits[unit.family];return [unit.origin[0]+(unit.mirror?kit.width-p[0]:p[0])-profile.centre[0],unit.origin[1]+p[1]-profile.centre[1]];};
 function part(stage,unit,source,a,b,low,high,thickness,offset,mat){if(b-a<.001||high-low<.001)return;const along=source.a[1]===source.b[1],start=along?Math.min(source.a[0],source.b[0]):Math.min(source.a[1],source.b[1]),point=along?[start+(a+b)/2,source.a[1]+offset]:[source.a[0]+offset,start+(a+b)/2],p=at(unit,point);stage.rows.push({mat,along,v:[p[0],(low+high)/2,p[1],along?b-a:thickness,high-low,along?thickness:b-a]});}
 function slabFace(stage,polygon,y){const shape=new THREE.Shape(polygon.map(([x,z])=>new THREE.Vector2(x,z))),g=new THREE.ShapeGeometry(shape);g.rotateX(Math.PI/2);g.translate(0,y,0);const p=g.attributes.position,index=g.index;for(let i=0;i<(index?.count||p.count);i++){const n=index?index.getX(i):i;stage.flats.push(p.getX(n),p.getY(n),p.getZ(n));}g.dispose();}
 function slabEdges(stage,base,omitActive=false){for(const edge of profile.slabEdges){if(omitActive&&edge.owner===profile.activeUnit)continue;const a=edge.a,b=edge.b,along=a[1]===b[1];stage.rows.push({mat:slab,v:[(a[0]+b[0])/2-profile.centre[0],base+.0015-.08,(a[1]+b[1])/2-profile.centre[1],along?Math.abs(b[0]-a[0]):.10,.16,along?.10:Math.abs(b[1]-a[1])]});}}
 for(let level=1;level<=floors;level++){
  const stage=level<floor?stages[0]:level===floor?stages[1]:stages[2],base=(level-1)*storey;
  for(const unit of profile.units){const kit=profile.kits[unit.family],selected=unit.id===profile.activeUnit;
   if(level===floor&&selected)continue; // The real apartment owns its full floor.
   const polygon=kit.slab.map(p=>at(unit,p));slabFace(stage,polygon,base+.0015);
   for(const source of kit.walls){const along=source.a[1]===source.b[1],length=Math.abs(source.b[along?0:1]-source.a[along?0:1]),height=Math.min(source.height||2.96,storey-.04),t=source.t,ops=(source.openings||[]).slice().sort((a,b)=>a.a-b.a);let previous=0;
    // Clip only the shared part. The A side above B/C's recessed north end
    // remains external and must not disappear with the shared side below it.
    const spans=unit.sideExposures[source.id]||[[0,length]];if(!spans.length)continue;
    const panel=(a,b,lo,hi,mat=wall,thickness=t,offset=0)=>{for(const [from,to] of spans)part(stage,unit,source,Math.max(a,from),Math.min(b,to),base+lo,base+hi,thickness,offset,mat);};
    if(source.guard){panel(0,length,.04,.88,glass,.025);panel(0,length,.90,.95,frame,.06);panel(0,length,.02,.055,frame,.06);for(const pos of [0,length])panel(Math.max(0,pos-.022),Math.min(length,pos+.022),.02,.95,frame,.045);continue;}
    for(const op of ops){panel(previous,op.a,0,height);const window=op.kind==='window',sliding=op.kind==='sliding',bottom=window?(op.bottom??.9):sliding?.05:0,top=op.top??(window?2.3:2.1),offset=op.exteriorSide?(op.exteriorSide*(t-(op.frameDepth||.065))/2):0;
     panel(op.a,op.b,0,Math.max(0,bottom));panel(op.a,op.b,top,height);
     if(window||sliding){panel(op.a,op.b,bottom,top,glass,.025,offset);for(const ratio of op.mullions||[0,.5,1]){const pos=op.id&&ratio===0?op.a+.0175:op.id&&ratio===1?op.b-.0175:op.a+(op.b-op.a)*ratio;panel(pos-.0175,pos+.0175,bottom,top,frame,.065,offset);}for(let rail of [{height:bottom,from:0,to:1},...(op.transoms||[]),{height:top,from:0,to:1}]){if(typeof rail==='number')rail={height:rail,from:0,to:1};panel(op.a+(op.b-op.a)*rail.from,op.a+(op.b-op.a)*rail.to,op.id?Math.max(bottom,rail.height-.025):rail.height-.025,op.id?Math.min(top,rail.height+.025):rail.height+.025,frame,.065,offset);}
     }else panel(op.a,op.b,0,top,door,.045);
     if(selected&&Math.abs(level-floor)<=1){const start=Math.min(source.a[along?0:1],source.b[along?0:1]),center=along?[start+(op.a+op.b)/2,source.a[1]+offset]:[source.a[0]+offset,start+(op.a+op.b)/2],p=at(unit,center);openings.push({floor:level,id:op.sourceId||op.id||op.door,wallId:source.id,kind:op.kind,center:[p[0],base+(bottom+top)/2,p[1]],bottom:base+bottom,top:base+top,width:op.b-op.a});}
     previous=op.b;
    }panel(previous,length,0,height);
   }
  }
  // Keep the shared core separate and schematic. Its walls do not supply
  // window columns for the selected apartment.
  for(const polygon of profile.common){const p=polygon.map(([x,z])=>[x-profile.centre[0],z-profile.centre[1]]);slabFace(stage,p,base+.0015);}
  slabEdges(stage,base,level===floor);
  for(const source of profile.commonWalls){const a=source.a,b=source.b,along=a[1]===b[1];stage.rows.push({mat:wall,v:[(a[0]+b[0])/2-profile.centre[0],base+(storey-.04)/2,(a[1]+b[1])/2-profile.centre[1],along?b[0]-a[0]:source.t,storey-.04,along?source.t:b[1]-a[1]]});}
 }
 slabEdges(stages[2],floors*storey);
 for(const stage of stages){for(const mat of [wall,frame,glass,slab,door]){const planar=mat===frame||mat===glass||mat===door,rows=stage.rows.filter(r=>r.mat===mat).map(r=>planar?[r.v[0],r.v[1],r.v[2],r.along?r.v[3]:r.v[5],r.v[4],1,r.along?0:Math.PI/2]:r.v),mesh=(planar?planes:boxes)(rows,mat,stage.group);if(mesh){mesh.userData.hostEnvelope=true;if(stage===stages[1])sectionBatches.push({mesh,rows,original:mesh.isInstancedMesh?null:mesh.geometry.attributes.position.array.slice(),vertices:planar?4:24});}}
  if(stage.flats.length){const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(stage.flats,3));g.computeVertexNormals();const mesh=addGeometry(stage.group,g,slab);mesh.userData.hostEnvelope=true;}
 }
 // Roof caps repeat the registered footprint, rather than the old 31.5m box.
 stages[2].flats=[];for(const unit of profile.units)slabFace(stages[2],profile.kits[unit.family].slab.map(p=>at(unit,p)),floors*storey+.0015);for(const polygon of profile.common)slabFace(stages[2],polygon.map(([x,z])=>[x-profile.centre[0],z-profile.centre[1]]),floors*storey+.0015);
 if(stages[2].flats.length){const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(stages[2].flats,3));g.computeVertexNormals();addGeometry(upper,g,slab);}
 for(const unit of profile.units){const kit=profile.kits[unit.family],p=kit.slab.map(p=>at(unit,p));unitBounds.push({id:unit.id,family:unit.family,min:[Math.min(...p.map(p=>p[0])),Math.min(...p.map(p=>p[1]))],max:[Math.max(...p.map(p=>p[0])),Math.max(...p.map(p=>p[1]))]});}
 let sectionHeight=Infinity;const dummy=new THREE.Object3D(),cutBase=(floor-1)*storey;
 function section(height){if(height===sectionHeight)return;sectionHeight=height;const cap=cutBase+height;for(const {mesh,rows,original,vertices} of sectionBatches){if(mesh.isInstancedMesh){rows.forEach((v,i)=>{const lo=v[1]-v[4]/2,hi=Math.min(v[1]+v[4]/2,cap),visible=hi>lo;dummy.position.set(v[0],(lo+hi)/2,v[2]);dummy.rotation.set(0,v[6]||0,0);dummy.scale.set(visible?v[3]:0,visible?hi-lo:0,visible?v[5]:0);dummy.updateMatrix();mesh.setMatrixAt(i,dummy.matrix);});mesh.instanceMatrix.needsUpdate=true;}else{const p=mesh.geometry.attributes.position;for(let i=0;i<p.count;i++){const row=rows[Math.floor(i/vertices)],visible=row[1]-row[4]/2<cap;p.setXYZ(i,visible?original[i*3]:row[0],visible?Math.min(original[i*3+1],cap):cap,visible?original[i*3+2]:row[2]);}p.needsUpdate=true;mesh.geometry.computeBoundingSphere();}}}
 return {upper,current,section,total:floors*storey,diagnostics:{family:profile.family,width:profile.width,activeCentre:profile.activeCentre,registration:'south-aligned metric unit; mirrored as one registered building',selectedFloorOmitted:true,unitBounds,openings,sourceHashes:profile.sourceHashes,placementConfirmed:false}};
}

// Registered bounds only: no floor lines, transparent shell or scene objects.
function createHouseBuildingBounds(data){
 let floor=18,height=3,total=24;
 return {rebuild(f,h,n){floor=f;height=h;total=n;},update(){},get bounds(){const profile=data.hostEnvelope,centre=profile?.activeCentre||data.apartmentCentre,points=(profile?.footprint||data.footprint).map(([x,z])=>[x-centre[0],z-centre[1]]);return new THREE.Box3(new THREE.Vector3(Math.min(...points.map(p=>p[0]))-.2,-(floor-1)*height,Math.min(...points.map(p=>p[1]))-.2),new THREE.Vector3(Math.max(...points.map(p=>p[0]))+.2,(total-floor+1)*height,Math.max(...points.map(p=>p[1]))+.2));},get diagnostics(){return {visible:false,enabled:false,floor,storeyHeight:height,totalFloors:total,bottom:-(floor-1)*height,top:(total-floor+1)*height,footprint:data.hostEnvelope?.footprint||data.footprint};}};
}

/* Reference-led outdoor massing, kept separate from the apartment bake source. */
function createHouseSiteContext(options){
 'use strict';
 const {renderer,data,group,mobile}=options;
 const unit=new THREE.BoxGeometry(1,1,1),materials=[],emissiveMaterials=[],ownedGeometry=new Set(),labels=[],mainGroups=new Map();
 const colour=h=>new THREE.Color(h).convertSRGBToLinear();
 // Night fill belongs to outdoor surfaces. It must not lift the apartment's
 // baked irradiance or depend on which overview happens to be selected.
 const nightFill={value:0};
 const material=(h,extra={})=>{const m=new THREE.MeshStandardMaterial({color:colour(h),roughness:.92,...extra});
  m.onBeforeCompile=shader=>{shader.uniforms.siteNightFill=nightFill;shader.fragmentShader='uniform float siteNightFill;\n'+shader.fragmentShader;shader.fragmentShader=shader.fragmentShader.replace('#include <lights_fragment_maps>',`vec3 siteNormal=inverseTransformDirection(geometry.normal,viewMatrix);
vec3 siteMoon=normalize(vec3(-0.42,0.57,-0.7));
irradiance+=PI*siteNightFill*(vec3(.20,.26,.38)*(.35+.65*max(siteNormal.y,0.0))+vec3(.11,.15,.22)*max(dot(siteNormal,siteMoon),0.0));
#include <lights_fragment_maps>`);};m.customProgramCacheKey=()=> 'phmt-outdoor-night-v1';materials.push(m);return m;};
 const asphalt=material('#505a60'),paving=material('#c2c0b2'),kerb=material('#e0dfd4'),grass=material('#819576'),wood=material('#927e61'),metal=material('#48585e'),white=material('#e6e3d4'),roof=material('#899396');
 const glow=new THREE.MeshBasicMaterial({color:'#ffdda1',transparent:true,opacity:0,depthWrite:false,toneMapped:false});
 const glass=new THREE.MeshStandardMaterial({color:colour('#637e87'),roughness:.3,metalness:.12,transparent:true,opacity:.6,depthWrite:false});
 // All road/paint/garden layers share one ground surface. This avoids coplanar
 // depth fighting even with a phone's depth buffer and a distant overview.
 const groundCanvas=document.createElement('canvas'),groundSize=mobile?1024:2048;groundCanvas.width=groundCanvas.height=groundSize;const gc=groundCanvas.getContext('2d'),sx=groundSize/680,sz=groundSize/520;
 gc.fillStyle='#a0ad98';gc.fillRect(0,0,groundSize,groundSize);gc.setTransform(sx,0,0,sz,420*sx,260*sz);
 const groundColour=m=>m.color?'#'+m.color.clone().convertLinearToSRGB().getHexString():'#d7d7c9';
 function groundRect(x,z,w,d,mat,angle=0){gc.save();gc.translate(x,z);gc.rotate(angle);gc.fillStyle=groundColour(mat);gc.fillRect(-w/2,-d/2,w,d);gc.restore();}
 const add=(parent,g,m)=>{const mesh=new THREE.Mesh(g,m);mesh.receiveShadow=false;mesh.castShadow=false;parent.add(mesh);return mesh;};
 function boxes(list,mat,parent=group,geom=unit){if(!list.length)return;if(parent===group&&geom===unit&&list.every(v=>v[1]<.4&&v[4]<.1)){for(const v of list)groundRect(v[0],v[2],v[3],v[5],mat,v[6]||0);return;}const instanced=renderer.capabilities.isWebGL2||renderer.extensions.has('ANGLE_instanced_arrays'),dummy=new THREE.Object3D();
  if(instanced){const mesh=new THREE.InstancedMesh(geom,mat,list.length);for(let i=0;i<list.length;i++){const v=list[i];dummy.position.set(v[0],v[1],v[2]);dummy.rotation.set(0,v[6]||0,0);dummy.scale.set(v[3],v[4],v[5]);dummy.updateMatrix();mesh.setMatrixAt(i,dummy.matrix);}mesh.frustumCulled=false;parent.add(mesh);return mesh;}
  // Merge copies for WebGL1 devices without ANGLE; never make one draw per tree/window.
  const positions=[],normals=[],uvs=[],indices=[];let count=0;for(const v of list){dummy.position.set(v[0],v[1],v[2]);dummy.rotation.set(0,v[6]||0,0);dummy.scale.set(v[3],v[4],v[5]);dummy.updateMatrix();const copy=geom.clone().applyMatrix4(dummy.matrix);positions.push(...copy.attributes.position.array);normals.push(...copy.attributes.normal.array);uvs.push(...copy.attributes.uv.array);if(copy.index){for(const n of copy.index.array)indices.push(n+count);}else{for(let n=0;n<copy.attributes.position.count;n++)indices.push(n+count);}count+=copy.attributes.position.count;copy.dispose();}const merged=new THREE.BufferGeometry();merged.setAttribute('position',new THREE.Float32BufferAttribute(positions,3));merged.setAttribute('normal',new THREE.Float32BufferAttribute(normals,3));merged.setAttribute('uv',new THREE.Float32BufferAttribute(uvs,2));merged.setIndex(indices);ownedGeometry.add(merged);return add(parent,merged,mat);
 }
 const rect=(x,z,w,d,y,mat,h=.035,parent=group)=>{if(parent===group&&y<.4){groundRect(x,z,w,d,mat);return;}return boxes([[x,y+h/2,z,w,h,d]],mat,parent);};
 function road(points,width,mat,y){gc.beginPath();gc.moveTo(...points[0]);for(const p of points.slice(1))gc.lineTo(...p);gc.lineWidth=width;gc.lineJoin='round';gc.strokeStyle=groundColour(mat);gc.stroke();}
 function label(text,x,y,z,size=8){const canvas=document.createElement('canvas');canvas.width=512;canvas.height=112;const ctx=canvas.getContext('2d');ctx.fillStyle='rgba(239,246,240,.94)';ctx.fillRect(0,0,512,112);ctx.strokeStyle='#365d52';ctx.lineWidth=5;ctx.strokeRect(3,3,506,106);ctx.fillStyle='#284e43';ctx.font='bold 46px Microsoft YaHei, sans-serif';ctx.textAlign='center';ctx.textBaseline='middle';ctx.fillText(text,256,56,490);const map=new THREE.CanvasTexture(canvas);map.encoding=THREE.sRGBEncoding;const sprite=new THREE.Sprite(new THREE.SpriteMaterial({map,depthTest:false,depthWrite:false,fog:false,sizeAttenuation:false}));sprite.position.set(x,y,z);sprite.scale.set(.046,.046*112/512,1);sprite.renderOrder=100;group.add(sprite);labels.push(sprite);return sprite;}
 function facade(base,variant){const canvas=document.createElement('canvas');canvas.width=128;canvas.height=128;const c=canvas.getContext('2d'),em=document.createElement('canvas');em.width=em.height=128;const e=em.getContext('2d');c.fillStyle=base;c.fillRect(0,0,128,128);e.fillStyle='#000';e.fillRect(0,0,128,128);
  c.fillStyle=variant?'#7b8384':'#aeb6b6';c.fillRect(0,0,5,128);c.fillStyle='#e0dfd6';c.fillRect(0,122,128,6);c.fillStyle='#646e72';c.fillRect(19,18,90,87);c.fillStyle='#b6c0c0';c.fillRect(22,20,84,82);const g=c.createLinearGradient(24,24,98,98);g.addColorStop(0,'#829ba7');g.addColorStop(.45,'#4a6574');g.addColorStop(1,'#344d5c');c.fillStyle=g;c.fillRect(25,24,78,74);c.fillStyle=variant===2?'#baac92':'#a8b8ba';c.fillRect(28,27,14,68);c.fillRect(91,27,9,68);c.fillStyle='#cbd2cd';c.fillRect(62,24,3,74);c.fillRect(24,63,79,3);c.fillStyle='rgba(26,36,43,.36)';c.fillRect(18,104,94,5);e.fillStyle=variant===1?'#d6a963':'#b9c5be';e.fillRect(28,27,72,68);e.fillStyle='#373f42';e.fillRect(62,24,3,74);e.fillRect(24,63,79,3);
  const atlas=document.createElement('canvas'),lit=document.createElement('canvas');atlas.width=lit.width=512;atlas.height=lit.height=1024;const ac=atlas.getContext('2d'),lc=lit.getContext('2d');lc.fillStyle='#000';lc.fillRect(0,0,512,1024);for(let row=0;row<8;row++)for(let col=0;col<4;col++){ac.drawImage(canvas,col*128,row*128);if((row*13+col*7+variant*3)%11<3)lc.drawImage(em,col*128,row*128);}
  function texture(source){if(!mobile)return new THREE.CanvasTexture(source);const small=document.createElement('canvas');small.width=source.width/2;small.height=source.height/2;small.getContext('2d').drawImage(source,0,0,small.width,small.height);return new THREE.CanvasTexture(small);}
  const map=texture(atlas),emissiveMap=texture(lit);for(const t of [map,emissiveMap]){t.encoding=THREE.sRGBEncoding;t.wrapS=t.wrapT=THREE.RepeatWrapping;t.anisotropy=Math.min(renderer.capabilities.getMaxAnisotropy(),mobile?2:4);}const m=material('#ffffff',{map,emissive:0xffffff,emissiveMap,emissiveIntensity:0});emissiveMaterials.push(m);return m;
 }
 const mainFacade=facade('#d1d3ce',0),rentalFacade=facade('#bbc3c2',1),oldFacade=facade('#c9c0a8',2),secondaryFacade=facade('#c8cdd0',0);
 // Source plan dimensions are deliberately orthogonal; no scanned diagonal walls.
 const genericCentre=data.genericFootprintCentre||data.footprintCentre,fp=(data.genericFootprint||data.footprint).map(([x,z])=>[x-genericCentre[0],z-genericCentre[1]]);
 const envelopeWall=material('#d5d6cf'),envelopeDoor=material('#787d75',{side:THREE.DoubleSide}),envelopeFrame=material('#48585e',{side:THREE.DoubleSide}),envelopeSlab=material('#c8c9be',{side:THREE.DoubleSide});
 const envelopeGlass=glass.clone();envelopeGlass.side=THREE.DoubleSide;const facadePlane=new THREE.PlaneGeometry(1,1);
 function shell(points,low,high,storey,mat,parent,excludeApartment=false){if(high-low<.01)return;const pos=[],uv=[];for(let i=0;i<points.length;i++){let a=points[i],b=points[(i+1)%points.length];if(excludeApartment){const west=6.2-data.footprintCentre[0];if(a[0]<=west&&b[0]<=west)continue;if(Math.abs(a[1]-b[1])<.001){a=[Math.max(a[0],west),a[1]];b=[Math.max(b[0],west),b[1]];}}const len=Math.hypot(b[0]-a[0],b[1]-a[1]);if(len<.01)continue;pos.push(a[0],low,a[1],a[0],high,a[1],b[0],low,b[1],b[0],low,b[1],a[0],high,a[1],b[0],high,b[1]);uv.push(0,low/storey/8,0,high/storey/8,len/2.65/4,low/storey/8,len/2.65/4,low/storey/8,0,high/storey/8,len/2.65/4,high/storey/8);}const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(pos,3));g.setAttribute('uv',new THREE.Float32BufferAttribute(uv,2));g.computeVertexNormals();ownedGeometry.add(g);add(parent,g,mat);}
 const capMaterial=roof.clone();capMaterial.side=THREE.DoubleSide;capMaterial.onBeforeCompile=roof.onBeforeCompile;capMaterial.customProgramCacheKey=roof.customProgramCacheKey;
 function cap(points,y,parent,mat){const shape=new THREE.Shape(points.map(([x,z])=>new THREE.Vector2(x,z))),g=new THREE.ShapeGeometry(shape);g.rotateX(Math.PI/2);g.translate(0,y,0);ownedGeometry.add(g);add(parent,g,capMaterial);}
 function buildingParts(parent,floors,h,host=false,floor=18){const total=floors*h,cut=(floor-1)*h,upper=new THREE.Group();parent.add(upper);if(host){shell(fp,0,Math.min(total,Math.max(0,cut-.03)),h,mainFacade,parent);if(!data.middleApartment)shell(fp,cut,Math.min(total,cut+h),h,mainFacade,parent,true);shell(fp,cut+Math.max(h+.15,3.2),total,h,mainFacade,upper);cap(fp,total,upper,roof);}else{shell(fp,0,total,h,mainFacade,parent);cap(fp,total,parent,roof);}
  const trims=[],rails=[],tints=[],balconies=[];for(let i=0;i<floors;i++){const y=i*h;if(host&&y>=cut-.01&&y<cut+2.8)continue;for(const x of [-9.1,9.5]){const v=[x,y+.05,8.2,5.2,.14,1.6];balconies.push(v);rails.push([x,y+.98,9,5.2,.055,.06]);tints.push([x,y+.6,9,5.15,.78,.018]);}if(i%3===0)trims.push([0,y+.025,7.99,31.5,.06,.10]);}
  const detailParent=host?upper:parent;boxes(balconies,paving,detailParent);boxes(rails,metal,detailParent);boxes(tints,glass,detailParent);boxes(trims,white,detailParent);
  boxes([[-14.9,total+.55,1.5,.35,1.1,13],[14.9,total+.55,1.5,.35,1.1,13],[0,total+.4,7.8,31,.8,.3],[0,total+1.4,-2,8.7,2.8,5.8]],white,detailParent);
  return {upper,total};
 }
 function lowBuilding(x,z,w,d,floors,mat,storey=3){const p=new THREE.Group();p.position.set(x,0,z);group.add(p);const points=[[-w/2,-d/2],[w/2,-d/2],[w/2,d/2],[-w/2,d/2]];shell(points,0,floors*storey,storey,mat,p);cap(points,floors*storey+.03,p,roof);rect(0,0,w+.3,d+.3,floors*storey,roof,.13,p);return p;}
 const [x0,z0,x1,z1]=data.plot.bounds;rect(0,0,x1-x0,z1-z0,-.17,grass,.10);rect(0,0,75,52,-.06,paving,.03);rect(0,-1,67,39,-.025,grass,.025);
 const stripes=[],streetTrees=[],lamps=[],lampHeads=[];
 for(const r of data.roads){const mat=r.kind==='path'?paving:asphalt;road(r.points,r.width+(r.kind==='street'||r.kind==='avenue'?5:1),kerb,-.075);road(r.points,r.width,mat,-.035);
  if(r.kind==='street'||r.kind==='avenue'){for(let i=1;i<r.points.length;i++){const [ax,az]=r.points[i-1],[bx,bz]=r.points[i],dx=bx-ax,dz=bz-az,len=Math.hypot(dx,dz),angle=Math.atan2(dx,dz);for(let n=5;n<len;n+=10){const x=ax+dx*n/len,z=az+dz*n/len;stripes.push([x,.015,z,.11,.008,4,angle]);}for(let n=10;n<len;n+=22){const x=ax+dx*n/len,z=az+dz*n/len;for(const side of [-1,1]){const xx=x+side*dz/len*(r.width/2+1.6),zz=z-side*dx/len*(r.width/2+1.6);streetTrees.push([xx,zz]);}}}if(r.id!=='north')label(r.name,(r.points[0][0]+r.points[1][0])/2,.8,(r.points[0][1]+r.points[1][1])/2,13);}
 }
 boxes(stripes,white);
 // Crossings at the documented street junctions and the east entrance.
 const crossings=[];for(const z of [-75,76])for(let x=59;x<=77;x+=1.1)crossings.push([x,.025,z-11,.5,.012,3.6]);for(let z=-6;z<=6;z+=1.1)crossings.push([56,.03,z,3.5,.012,.5]);boxes(crossings,white);
 // Paving, activity spaces and ancillary buildings from G01; planting is illustrative.
 rect(-33,12,15,15,.018,paving);rect(-33,12,12.5,12.5,.055,material('#9caa91'));road([[-39,6],[-27,6],[-27,18],[-39,18],[-39,6]],.08,white,.084);
 rect(34,48,14,8,.02,material('#c7b68f'));for(const f of data.facilities){const p=lowBuilding(f.position[0],f.position[1],...f.size,1,secondaryFacade,f.height);if(f.id==='gate'){p.scale.set(1,1,1);boxes([[f.position[0],3.8,f.position[1],5,.18,9]],roof);} }
 rect(0,-57,92,4,.025,paving);const parking=[];for(let i=0;i<15;i++){const x=-42+i*5.8;parking.push([x,0,-55.8,.07,.012,3.6]);}boxes(parking,white);
 const bench=[];for(const z of [-16,17])for(const x of [-19,0,19]){bench.push([x,.48,z,3,.14,.65],[x,.85,z+.31,3,.65,.11]);}boxes(bench,wood);
 const leaf=material('#4f725b'),bark=material('#7c7060'),leafGeometry=new THREE.IcosahedronGeometry(1,mobile?0:1),trunkGeometry=new THREE.CylinderGeometry(1,1,1,5);
 let randomSeed=20261130;const random=()=>{randomSeed=(1664525*randomSeed+1013904223)>>>0;return randomSeed/4294967296;};
 for(const x of [-50,51])for(let z=-56;z<=58;z+=9)streetTrees.push([x,z]);for(const z of [-57,57])for(let x=-44;x<=44;x+=11)streetTrees.push([x,z]);for(let i=0;i<23;i++){const angle=i/23*Math.PI*2;streetTrees.push([Math.cos(angle)*29,Math.sin(angle)*18-1]);}
 const trunks=[],crowns=[];for(const [x,z] of streetTrees){const h=3.7+random()*2;trunks.push([x,h*.35,z,.17,h*.7,.17]);crowns.push([x,h*.8,z,1.5+random()*.6,1.6+random()*.6,1.5+random()*.6]);}boxes(trunks,bark,group,trunkGeometry);boxes(crowns,leaf,group,leafGeometry);
 for(const z of [-21,20])for(const x of [-42,-18,16,42]){lamps.push([x,2,z,.10,4,.10]);lampHeads.push([x,4.05,z,.4,.18,.5]);}
 // Illustrative road luminaires accompany the existing street model. Their
 // broad ground pools share the terrain emissive map, without extra overlays
 // or a per-lamp realtime light/shadow cost on WebGL1.
 for(const r of data.roads.filter(r=>r.kind==='street'||r.kind==='avenue'))for(let i=1;i<r.points.length;i++){
  const [ax,az]=r.points[i-1],[bx,bz]=r.points[i],dx=bx-ax,dz=bz-az,len=Math.hypot(dx,dz);
  for(let d=15;d<len;d+=28){const x=ax+dx*d/len,z=az+dz*d/len,offset=r.width/2+.7,xx=x+dz/len*offset,zz=z-dx/len*offset;lamps.push([xx,2.65,zz,.10,5.3,.10]);lampHeads.push([xx,5.35,zz,.65,.16,.45]);}
 }
 boxes(lamps,metal);boxes(lampHeads,glow);
 const cars=[];for(let i=0;i<9;i++)cars.push([-39+i*10,0.72,-56,1.8,1.35,3.7]);boxes(cars,material('#a0a9a7'));const carGlass=[];for(const v of cars)carGlass.push([v[0],1.35,v[2]-.25,1.65,.65,1.7]);boxes(carGlass,material('#40555d'));
 for(const s of data.surroundings){for(const [x,z,f,w,d] of s.buildings)lowBuilding(x,z,w,d,f,s.id==='west-rental'?rentalFacade:s.id==='east-context'?secondaryFacade:oldFacade);}
 const groundMap=new THREE.CanvasTexture(groundCanvas);groundMap.encoding=THREE.sRGBEncoding;groundMap.anisotropy=Math.min(renderer.capabilities.getMaxAnisotropy(),4);
 const lightCanvas=document.createElement('canvas');lightCanvas.width=lightCanvas.height=groundSize;const lc=lightCanvas.getContext('2d');lc.fillStyle='#000';lc.fillRect(0,0,groundSize,groundSize);lc.setTransform(sx,0,0,sz,420*sx,260*sz);lc.globalCompositeOperation='lighter';for(const v of lampHeads){const x=v[0],z=v[2],radius=v[1]>5?12:9,g=lc.createRadialGradient(x,z,0,x,z,radius);g.addColorStop(0,'#d6ad64');g.addColorStop(.25,'#967844');g.addColorStop(.65,'#3d3323');g.addColorStop(1,'#000');lc.fillStyle=g;lc.fillRect(x-radius,z-radius,radius*2,radius*2);}const groundEmissive=new THREE.CanvasTexture(lightCanvas);groundEmissive.encoding=THREE.sRGBEncoding;
 const groundGeo=new THREE.PlaneGeometry(680,520);groundGeo.rotateX(-Math.PI/2);const groundMat=material('#ffffff',{map:groundMap,emissive:0xffffff,emissiveMap:groundEmissive,emissiveIntensity:0});emissiveMaterials.push(groundMat);const groundMesh=add(group,groundGeo,groundMat);groundMesh.name='phmt-textured-ground';groundMesh.position.set(-80,-.21,0);
 // Surround the mapped rectangle with adjacent faces, never an underlay.
 // Five centimetres above the old 2km platform still fought for depth at range.
 const outerVertices=[],outerIndices=[];
 for(const [left,top,right,bottom] of [[-1000,-1000,1000,-260],[-1000,260,1000,1000],[-1000,-260,-420,260],[260,-260,1000,260]]){const i=outerVertices.length/3;outerVertices.push(left,-.21,top,left,-.21,bottom,right,-.21,bottom,right,-.21,top);outerIndices.push(i,i+1,i+2,i,i+2,i+3);}
 const outerGeometry=new THREE.BufferGeometry();outerGeometry.setAttribute('position',new THREE.Float32BufferAttribute(outerVertices,3));outerGeometry.setIndex(outerIndices);outerGeometry.computeVertexNormals();const outerGround=add(group,outerGeometry,material('#a0ad98'));outerGround.name='phmt-outer-ground';
 const staticProps=[];for(const b of data.buildings){const p=new THREE.Group();p.position.set(...[b.position[0],0,b.position[1]]);group.add(p);mainGroups.set(b.id,p);const t=label(b.name,b.position[0],75.8,b.position[1],10);staticProps.push(t);}
 let side='west',selected=data.defaultBuilding,floor=18,height=3,elevation=51,overview='apartment',mode='orbit',hostUpper=null,hostDetail=null,hostEnvelope=null,mainDetails=[];
 function disposeChildren(parent){while(parent.children.length){const obj=parent.children[0];obj.traverse(m=>{if(m.isInstancedMesh)m.dispose();if(m.geometry&&ownedGeometry.has(m.geometry)){m.geometry.dispose();ownedGeometry.delete(m.geometry);}});parent.remove(obj);}}
 function rebuild(){hostEnvelope=null;hostDetail=null;const family=window.HOUSE_RESIDENCES?.buildings[selected]?.middleFamily,profile=data.residenceEnvelopes?.[family];if(profile)data.hostEnvelope={...profile,...(window.HOUSE_APARTMENT?{}:{activeUnit:'a-west',activeCentre:[3.1,6.25]})};for(const b of data.buildings){const parent=mainGroups.get(b.id);parent.scale.x=b.id===selected&&side==='east'?-1:1;disposeChildren(parent);const registered=b.id===selected&&data.hostEnvelope,detail=registered?createHouseApartmentEnvelope({profile:data.hostEnvelope,parent,floors:b.floors,storey:height,floor,boxes,planes:(list,mat,p)=>boxes(list,mat,p,facadePlane),addGeometry:(parent,g,mat)=>{ownedGeometry.add(g);return add(parent,g,mat);},materials:{wall:envelopeWall,frame:envelopeFrame,glass:envelopeGlass,slab:envelopeSlab,door:envelopeDoor}}):buildingParts(parent,b.floors,height,b.id===selected,floor);if(b.id===selected){hostUpper=detail.upper;hostDetail=registered?detail:null;hostEnvelope=detail.diagnostics||null;}}mainDetails=data.buildings.map(b=>({id:b.id,floors:b.floors,position:b.position.slice(),height:b.floors*height}));setVisibility();}
 function anchor(){const b=data.buildings.find(b=>b.id===selected),profile=data.hostEnvelope,centre=profile?.activeCentre||data.apartmentCentre,footprint=profile?.centre||data.footprintCentre;return [b.position[0]+(side==='east'?-1:1)*(centre[0]-footprint[0]),b.position[1]+centre[1]-footprint[1]];}
 function setVisibility(){if(hostUpper)hostUpper.visible=mode==='walk'||overview!=='apartment';hostDetail?.section(mode==='orbit'&&overview==='apartment'?Number(document.getElementById('wallHeight').value):Infinity);for(const [id,p] of mainGroups)p.visible=!data.hostEnvelope||overview!=='building'||id===selected;for(const t of labels)t.visible=overview==='community';}
 function setLocation(id){if(!data.buildings.some(b=>b.id===id))return;selected=id;rebuild();setElevation(floor,height);}
 function setElevation(f,h){const changed=h!==height||f!==floor;floor=f;height=h;elevation=(f-1)*h;const a=anchor();group.position.set(-a[0],-elevation,-a[1]);if(changed)rebuild();for(let i=0;i<staticProps.length;i++)staticProps[i].position.y=data.buildings[i].floors*h+8;}
 function update(p,view){mode=view;nightFill.value=p.id==='night'?1:0;emissiveMaterials.forEach((m,i)=>m.emissiveIntensity=p.night*(i===0?.24:.34));glow.opacity=p.night;setVisibility();}
 function setOverview(value){overview=value;setVisibility();}
 function localPoint(x,z,y=0){const a=anchor();return new THREE.Vector3(x-a[0],y-elevation,z-a[1]);}
 rebuild();setElevation(floor,height);
 return {update,setLocation,setElevation,setOverview,setSide(value){side=value;rebuild();setElevation(floor,height);},localPoint,get bounds(){return new THREE.Box3(localPoint(-68,-89,0),localPoint(82,91,24*height+8));},get diagnostics(){return {sourceRevision:data.revision,apartmentSide:side,selectedBuilding:selected,locationConfirmed:data.locationConfirmed,overview,mainBuildings:mainDetails,mainBuildingCount:data.buildings.length,districtBuildings:data.surroundings[0].buildings.length,cityBuildings:data.surroundings.slice(1).reduce((n,s)=>n+s.buildings.length,0),trees:trunks.length,roads:data.roads.map(({id,name,width,points})=>({id,name,width,points})),facilities:data.facilities.map(f=>f.id),anchor:anchor(),horizontalOffset:[group.position.x,group.position.z],hostUpperVisible:hostUpper?.visible,hostEnvelope,nightLighting:{outdoorFill:nightFill.value,luminaireCount:lampHeads.length,groundPools:'shared terrain emissive texture',illustrative:true,affectsApartmentMaterials:false},sourceAccuracy:data.coordinates.accuracy,castOutdoorShadows:false,instancing:!!(renderer.capabilities.isWebGL2||renderer.extensions.has('ANGLE_instanced_arrays'))};}};
}

function createRoomFinishes(options){
 const rooms=options.rooms,renderer=options.renderer,roof=options.roof,meshes=options.meshes;
 const surfaces=['wall','ceiling','floor'],settings={},entries=[],textures={},defaults={};
 const choices={wall:[['paint','哑光乳胶漆'],['plaster','细纹灰泥'],['wood','木饰面'],['tile','瓷砖'],['concrete','清水混凝土']],ceiling:[['paint','哑光乳胶漆'],['plaster','细纹灰泥'],['wood','木饰面'],['concrete','清水混凝土']],floor:[['wood','木地板'],['parquet','人字拼木地板'],['tile','瓷砖'],['stone','石材'],['concrete','清水混凝土']]};
 for(const r of rooms){const wet=['bath','kitchen','storage','balcony','equipment1','equipment2'].includes(r.id);settings[r.id]={wall:{color:'#e8ece5',material:'paint'},ceiling:{color:'#e5e5dc',material:'paint'},floor:{color:wet?'#c5d0c9':'#c9baa2',material:wet?'tile':'wood'}};defaults[r.id]=JSON.parse(JSON.stringify(settings[r.id]));}
 function texture(kind,surface){const rebuilt=options.assets.maps(['wood','parquet','stone'].includes(kind)?kind:'none');if(rebuilt)return rebuilt.color;const key=kind==='wood'?kind+'-'+surface:kind;if(textures[key])return textures[key];const c=document.createElement('canvas');c.width=c.height=256;const ctx=c.getContext('2d');ctx.fillStyle='#f6f6f6';ctx.fillRect(0,0,256,256);let seed=119;function rand(){seed=(seed*1664525+1013904223)>>>0;return seed/4294967296;}
  if(kind==='wood'){const vertical=surface!=='floor';if(vertical){ctx.translate(256,0);ctx.rotate(Math.PI/2);}for(let row=0;row<5;row++){const y=row*51.2,v=235+Math.floor(rand()*6);ctx.fillStyle='rgb('+v+','+v+','+v+')';ctx.fillRect(0,y,256,52);ctx.fillStyle='rgba(100,100,100,.15)';ctx.fillRect(0,y,256,.65);if(!vertical){const off=(row%2?130:34)+rand()*25;ctx.fillRect(off,y,.65,51.2);}for(let n=0;n<64;n++){const gy=y+rand()*51.2,wave=1+rand()*2;ctx.strokeStyle='rgba(100,100,100,'+(.012+rand()*.025)+')';ctx.lineWidth=.35+rand()*.5;ctx.beginPath();ctx.moveTo(-2,gy);ctx.bezierCurveTo(78,gy-wave,171,gy+wave,258,gy);ctx.stroke();}}}
  else if(kind==='parquet'){for(let column=-1;column<3;column++)for(let row=-3;row<10;row++)for(const side of [-1,1]){const x=column*128+64,y=row*32,v=226+Math.floor(rand()*15);ctx.beginPath();ctx.moveTo(x,y);ctx.lineTo(x+side*64,y+32);ctx.lineTo(x+side*64,y+62.5);ctx.lineTo(x,y+30.5);ctx.closePath();ctx.fillStyle='rgb('+v+','+v+','+v+')';ctx.fill();ctx.strokeStyle='rgba(70,70,70,.18)';ctx.lineWidth=.65;ctx.stroke();for(let line=0;line<12;line++){const offset=2+line*2.3;ctx.beginPath();ctx.moveTo(x,y+offset);ctx.lineTo(x+side*64,y+32+offset);ctx.strokeStyle='rgba(90,90,90,.025)';ctx.stroke();}}}
  else if(kind==='tile'){ctx.fillStyle='#dddddd';ctx.fillRect(0,0,2,256);ctx.fillRect(0,0,256,2);}
  else {const image=ctx.getImageData(0,0,256,256);for(let i=0;i<image.data.length;i+=4){const v=kind==='paint'?245+rand()*8:kind==='plaster'?229+rand()*23:kind==='concrete'?210+rand()*32:234+rand()*17;image.data[i]=image.data[i+1]=image.data[i+2]=v;}ctx.putImageData(image,0,0);if(kind==='stone'){for(let i=0;i<12;i++){ctx.strokeStyle='rgba(110,110,110,.14)';ctx.lineWidth=1;ctx.beginPath();const y=rand()*256;ctx.moveTo(0,y);ctx.bezierCurveTo(80,y+40,160,y-50,256,y+20);ctx.stroke();}}}
  const map=new THREE.CanvasTexture(c);map.encoding=THREE.sRGBEncoding;map.wrapS=map.wrapT=THREE.RepeatWrapping;map.anisotropy=Math.min(renderer.capabilities.getMaxAnisotropy(),4);textures[key]=map;return map;
 }
 function dataTexture(kind,surface,channel){const rebuilt=options.assets.maps(['wood','parquet','stone'].includes(kind)?kind:'none');if(rebuilt&&channel==='roughness')return rebuilt.roughness;const key='data-'+kind+'-'+surface+'-'+channel;if(textures[key])return textures[key];const source=texture(kind,surface),c=document.createElement('canvas');c.width=c.height=256;const ctx=c.getContext('2d');ctx.drawImage(source.image,0,0);if(channel==='roughness'){const image=ctx.getImageData(0,0,256,256);for(let i=0;i<image.data.length;i+=4){const v=224+(image.data[i]-235)*.7;image.data[i]=image.data[i+1]=image.data[i+2]=v;}ctx.putImageData(image,0,0);}const tx=new THREE.CanvasTexture(c);tx.encoding=THREE.LinearEncoding;tx.wrapS=tx.wrapT=THREE.RepeatWrapping;tx.anisotropy=Math.min(renderer.capabilities.getMaxAnisotropy(),4);textures[key]=tx;return tx;}
 function roomAt(x,z){return rooms.find(r=>x>=r.x-1e-5&&x<=r.x+r.w+1e-5&&z>=r.z-1e-5&&z<=r.z+r.d+1e-5);}
 function configure(entry){const value=settings[entry.room.id][entry.kind],m=entry.material;m.userData.houseRoom=entry.room.id;m.userData.houseReflectionStrength=entry.kind==='ceiling'?.6:1;m.color.set(value.color).convertSRGBToLinear();m.map=texture(value.material,entry.kind);const rebuilt=options.assets.maps(['wood','parquet','stone'].includes(value.material)?value.material:'none');m.normalMap=rebuilt?.normal||null;m.normalScale.set(.18,.18);m.bumpMap=rebuilt||value.material==='paint'?null:dataTexture(value.material,entry.kind,'height');m.roughnessMap=dataTexture(value.material,entry.kind,'roughness');m.bumpScale=['wood','parquet'].includes(value.material)?.002:value.material==='tile'?.004:.008;m.roughness=value.material==='tile'?.35:value.material==='stone'?.43:['wood','parquet'].includes(value.material)?.48:.86;m.metalness=0;m.vertexColors=false;m.needsUpdate=true;}
 function cloneMaterial(base,r,kind){const material=base.clone();material.onBeforeCompile=base.onBeforeCompile;material.customProgramCacheKey=base.customProgramCacheKey;const entry={room:r,kind,material};entries.push(entry);configure(entry);return material;}
 function clip(poly,axis,bound,keepGreater){const result=[];for(let i=0;i<poly.length;i++){const a=poly[i],b=poly[(i+1)%poly.length],av=a.world[axis]-bound,bv=b.world[axis]-bound,ai=keepGreater?av>=-1e-7:av<=1e-7,bi=keepGreater?bv>=-1e-7:bv<=1e-7;if(ai)result.push(a);if(ai!==bi){const t=av/(av-bv),v={};for(const key of ['position','normal','uv','uv2','color','world'])if(a[key])v[key]=a[key].map((n,k)=>n+(b[key][k]-n)*t);result.push(v);}}return result;}
 const cutsX=[...new Set(rooms.reduce((a,r)=>a.concat([r.x,r.x+r.w]),[]))].sort((a,b)=>a-b),cutsZ=[...new Set(rooms.reduce((a,r)=>a.concat([r.z,r.z+r.d]),[]))].sort((a,b)=>a-b);
 for(const mesh of meshes){if(mesh.userData.floorFill){mesh.visible=false;continue;}const kind=mesh===roof?'ceiling':mesh.userData.surface;if(!kind)continue;const old=mesh.geometry,base=mesh.material,materials=[base],lookup={},output={position:[],normal:[],uv:[],uv2:[]},groups=[];if(old.attributes.color)output.color=[];
  mesh.updateMatrix();const matrix=mesh.matrix,normalMatrix=new THREE.Matrix3().getNormalMatrix(matrix),position=old.attributes.position,index=old.index;const count=index?index.count:position.count;
  function vertex(i){const v={};for(const key of Object.keys(output)){const a=old.attributes[key];v[key]=Array.from(a.array.slice(i*a.itemSize,(i+1)*a.itemSize));}v.world=new THREE.Vector3().fromArray(v.position).applyMatrix4(matrix).toArray();return v;}
  function emit(poly,materialIndex){if(poly.length<3)return;const start=output.position.length/3;for(let i=1;i<poly.length-1;i++){const a=poly[0].world,b=poly[i].world,c=poly[i+1].world;const area=new THREE.Vector3().fromArray(b).sub(new THREE.Vector3().fromArray(a)).cross(new THREE.Vector3().fromArray(c).sub(new THREE.Vector3().fromArray(a))).lengthSq();if(area<1e-15)continue;for(const v of [poly[0],poly[i],poly[i+1]])for(const key of Object.keys(output)){if(key==='uv'){const n=new THREE.Vector3().fromArray(v.normal).applyMatrix3(normalMatrix);output.uv.push(Math.abs(n.y)>.5?v.world[0]:Math.abs(n.x)>.5?v.world[2]:v.world[0],Math.abs(n.y)>.5?v.world[2]:v.world[1]);}else output[key].push(...v[key]);}}
   const added=output.position.length/3-start;if(added)groups.push({start,count:added,materialIndex});}
  for(let tri=0;tri<count;tri+=3){const poly=[0,1,2].map(k=>vertex(index?index.getX(tri+k):tri+k));const normal=new THREE.Vector3().fromArray(poly[0].normal).applyMatrix3(normalMatrix).normalize();const finishFace=kind==='wall'?Math.abs(normal.y)<.5:kind==='floor'?normal.y>.5:normal.y<-.5;if(!finishFace){emit(poly,0);continue;}
   const xs=poly.map(v=>v.world[0]),zs=poly.map(v=>v.world[2]),minX=Math.min(...xs),maxX=Math.max(...xs),minZ=Math.min(...zs),maxZ=Math.max(...zs);const xx=[minX,...cutsX.filter(x=>x>minX+1e-6&&x<maxX-1e-6),maxX],zz=[minZ,...cutsZ.filter(z=>z>minZ+1e-6&&z<maxZ-1e-6),maxZ];
   for(let xi=0;xi<xx.length-1;xi++)for(let zi=0;zi<zz.length-1;zi++){let piece=poly;if(maxX-minX>1e-6){piece=clip(piece,0,xx[xi],true);piece=clip(piece,0,xx[xi+1],false);}if(maxZ-minZ>1e-6){piece=clip(piece,2,zz[zi],true);piece=clip(piece,2,zz[zi+1],false);}if(piece.length<3)continue;const x=piece.reduce((s,v)=>s+v.world[0],0)/piece.length+normal.x*.025,z=piece.reduce((s,v)=>s+v.world[2],0)/piece.length+normal.z*.025,r=roomAt(x,z)||(mesh.userData.floorReturn?rooms.find(r=>r.id===mesh.userData.roomId):null);if(kind==='floor'&&r&&mesh.userData.roomId&&r.id!==mesh.userData.roomId)continue;let mi=0;if(r){const key=r.id+kind;if(lookup[key]===undefined){lookup[key]=materials.length;materials.push(cloneMaterial(base,r,kind));}mi=lookup[key];}emit(piece,mi);}
  }
  // Coalesce each material into one draw group for mobile WebGL.
  const packed={};for(const key of Object.keys(output))packed[key]=[];const geom=new THREE.BufferGeometry();for(let mi=0;mi<materials.length;mi++){const start=packed.position.length/3;for(const g of groups){if(g.materialIndex!==mi)continue;for(const key of Object.keys(output)){const size=key==='uv'||key==='uv2'?2:3;packed[key].push(...output[key].slice(g.start*size,(g.start+g.count)*size));}}const count=packed.position.length/3-start;if(count)geom.addGroup(start,count,mi);}for(const key of Object.keys(packed))geom.setAttribute(key,new THREE.Float32BufferAttribute(packed[key],key==='uv'||key==='uv2'?2:3));geom.computeBoundingSphere();mesh.geometry=geom;mesh.material=materials;old.dispose();
 }
 const select=document.getElementById('finishRoom');for(const r of rooms){const option=document.createElement('option');option.value=r.id;option.textContent=r.name+(r.id==='equipment1'?'（南）':r.id==='equipment2'?'（北）':'');select.appendChild(option);}
 let active=rooms[0].id,scope='room';const outdoor=id=>id.startsWith('equipment'),targets=kind=>rooms.filter(r=>(scope==='all'||r.id===active)&&(kind!=='ceiling'||!outdoor(r.id)));
 function sync(){active=select.value;select.disabled=scope==='all';document.querySelectorAll('[data-finish-scope]').forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.finishScope===scope)));document.getElementById('previewFinishRoom').disabled=scope==='all';document.getElementById('resetFinishes').textContent=scope==='all'?'恢复全屋默认材质':'恢复此房间默认材质';
  const mixed=[];for(const kind of surfaces){const available=targets(kind),data=settings[(scope==='all'?available[0]?.id:active)||active][kind],cap=kind.charAt(0).toUpperCase()+kind.slice(1),input=document.getElementById('finish'+cap+'Color'),menu=document.getElementById('finish'+cap+'Material');input.value=data.color;menu.value=data.material;const disabled=kind==='ceiling'&&scope==='room'&&outdoor(active);input.disabled=menu.disabled=disabled;if(scope==='all'&&available.some(r=>JSON.stringify(settings[r.id][kind])!==JSON.stringify(data)))mixed.push({wall:'墙面',floor:'地板',ceiling:'天花板'}[kind]);}
  document.getElementById('finishNote').textContent=scope==='all'?'每项调整应用到全屋；天花板应用于室内房间及阳台。'+(mixed.length?'当前'+mixed.join('、')+'有不同设置，修改后统一。':''):outdoor(active)?'设备平台没有天花板，可调整围墙与地板。':'共享墙体两侧可分别设置，修改即时生效。';
 }
 document.querySelectorAll('[data-finish-scope]').forEach(b=>b.onclick=()=>{scope=b.dataset.finishScope;sync();});
 for(const kind of surfaces){const cap=kind.charAt(0).toUpperCase()+kind.slice(1),input=document.getElementById('finish'+cap+'Color'),menu=document.getElementById('finish'+cap+'Material');for(const choice of choices[kind]){const option=document.createElement('option');option.value=choice[0];option.textContent=choice[1];menu.appendChild(option);}const change=()=>{const ids=targets(kind).map(r=>r.id);for(const id of ids)settings[id][kind]={color:input.value,material:menu.value};entries.filter(e=>ids.includes(e.room.id)&&e.kind===kind).forEach(configure);sync();};input.oninput=change;menu.onchange=change;}
 select.onchange=sync;document.getElementById('resetFinishes').onclick=()=>{const ids=scope==='all'?rooms.map(r=>r.id):[active];for(const id of ids)settings[id]=JSON.parse(JSON.stringify(defaults[id]));entries.filter(e=>ids.includes(e.room.id)).forEach(configure);sync();};sync();
 return {selectRoom(id){if(settings[id]){select.value=id;sync();}},restore(data){if(!data||typeof data!=='object')return;for(const r of rooms)for(const kind of surfaces){const v=data[r.id]?.[kind];if(v&&/^#[0-9a-f]{6}$/i.test(v.color)&&choices[kind].some(c=>c[0]===v.material))settings[r.id][kind]={color:v.color,material:v.material};}entries.forEach(configure);sync();},get diagnostics(){return {scope,rooms:JSON.parse(JSON.stringify(settings)),surfaces:entries.length,materialCounts:rooms.map(r=>({id:r.id,wall:entries.filter(e=>e.room===r&&e.kind==='wall').length,ceiling:entries.filter(e=>e.room===r&&e.kind==='ceiling').length,floor:entries.filter(e=>e.room===r&&e.kind==='floor').length}))};}};
}

function createPlanGlazing(options){
 const group=new THREE.Group();options.root.add(group);
 const white=new THREE.MeshBasicMaterial({color:'#f5f7f5',toneMapped:false});white.color.convertSRGBToLinear();
 const ink=new THREE.LineBasicMaterial({color:'#536d68',toneMapped:false});ink.color.convertSRGBToLinear();
 for(const w of options.walls)for(const op of w.openings||[]){
  if(op.kind!=='window'&&op.kind!=='sliding')continue;
  const along=w.a[1]===w.b[1],mid=(op.a+op.b)/2,length=op.b-op.a,t=w.t;
  const fill=new THREE.Mesh(new THREE.BoxGeometry(along?length:t+.004,.004,along?t+.004:length),white);fill.position.set(w.a[0]+(along?mid:0),.196,w.a[1]+(along?0:mid));group.add(fill);
  if(op.scheme==='floor-to-ceiling-2025'){
   const offset=op.exteriorSide*(t-op.frameDepth)/2;
   const p=(u,v)=>new THREE.Vector3(w.a[0]+(along?u:v),.208,w.a[1]+(along?v:u)),points=[];
   for(const d of [-op.frameDepth/2,op.frameDepth/2])points.push(p(op.a,offset+d),p(op.b,offset+d));
   for(const ratio of op.mullions)points.push(p(op.a+ratio*length,offset-op.frameDepth/2),p(op.a+ratio*length,offset+op.frameDepth/2));
   group.add(new THREE.LineSegments(new THREE.BufferGeometry().setFromPoints(points),ink));continue;
  }
  const points=[],p=(u,v)=>new THREE.Vector3(w.a[0]+(along?u:-v),.201,w.a[1]+(along?v:u));
  for(const v of [-t/2,-t/6,t/6,t/2])points.push(p(op.a,v),p(op.b,v));
  for(const u of [op.a,op.b])points.push(p(u,-t/2),p(u,t/2));
  group.add(new THREE.LineSegments(new THREE.BufferGeometry().setFromPoints(points),ink));
 }
 return {update(mode){group.visible=mode==='plan';}};
}

// Independent overlay: it never enters the lighting/collision meshes or replaces finishes.
function createBearingMarkers(options){
 const group=new THREE.Group();options.root.add(group);
 const material=new THREE.MeshBasicMaterial({color:'#b4513f',toneMapped:false,polygonOffset:true,polygonOffsetFactor:-1,polygonOffsetUnits:-1});
 material.color.convertSRGBToLinear();
 const pieces=[];
 for(const wall of options.meshes){const fill=wall.userData.junction;if(!fill?.bearing)continue;const p=wall.geometry.parameters,mesh=new THREE.Mesh(new THREE.BoxGeometry(p.width+.004,1,p.depth+.004),material);mesh.position.set(wall.position.x,0,wall.position.z);group.add(mesh);pieces.push({mesh,wall,originalHeight:p.height});}
 for(const section of options.sections){
  const alongX=section.a[1]===section.b[1],a=Math.min(section.a[alongX?0:1],section.b[alongX?0:1]),b=Math.max(section.a[alongX?0:1],section.b[alongX?0:1]),fixed=section.a[alongX?1:0];
  for(const wall of options.meshes){
   if(wall.userData.surface!=='wall')continue;
   const p=wall.geometry.parameters,center=alongX?wall.position.x:wall.position.z,wallFixed=alongX?wall.position.z:wall.position.x,width=alongX?p.width:p.depth,thickness=alongX?p.depth:p.width;
   // Source-black strokes and model walls were calibrated independently.
   // Intersect their actual rectangles instead of requiring identical width
   // and centreline values (which discarded every B/C source marker).
   const crossLow=Math.max(fixed-section.t/2,wallFixed-thickness/2),crossHigh=Math.min(fixed+section.t/2,wallFixed+thickness/2);
   if(crossHigh-crossLow<.002)continue;
   const start=Math.max(a,center-width/2),end=Math.min(b,center+width/2);if(end-start<.002)continue;
   const cross=(crossLow+crossHigh)/2,band=crossHigh-crossLow;
   const mesh=new THREE.Mesh(new THREE.BoxGeometry(alongX?end-start:band,1,alongX?band:end-start),material);mesh.position.set(alongX?(start+end)/2:cross,0,alongX?cross:(start+end)/2);group.add(mesh);pieces.push({mesh,wall,originalHeight:p.height});
  }
 }
 return {update(mode){group.visible=mode!=='walk'&&document.getElementById('showBearing').checked;document.getElementById('bearingLegend').hidden=!group.visible;for(const {mesh,wall,originalHeight} of pieces){mesh.visible=wall.visible;if(!wall.visible)continue;const height=originalHeight*wall.scale.y,band=mode==='plan'?height:Math.min(.075,height),top=wall.position.y+height/2;mesh.scale.y=band;mesh.position.y=top-band/2+.004;}},get diagnostics(){return {source:'原图实黑区域',sections:options.sections.length,pieces:pieces.length,visible:group.visible};}};
}

function createHouseDoors(options){
 const group=new THREE.Group();options.root.add(group);
 const planGroup=new THREE.Group();options.root.add(planGroup);planGroup.visible=false;
 const planMaterial=new THREE.LineBasicMaterial({color:'#38564d',toneMapped:false,depthTest:false});
 planMaterial.color.convertSRGBToLinear();
 const items=[],segments={value:Array.from({length:16},()=>new THREE.Vector4(1000,1000,1000,1000))};
 const normalWood=new THREE.MeshStandardMaterial({color:'#b9a389',roughness:.74});
 const entryFinish=new THREE.MeshStandardMaterial({color:'#443c34',roughness:.66,metalness:.08});
 const frameFinish=new THREE.MeshStandardMaterial({color:'#c5baaa',roughness:.82});
 const bronze=new THREE.MeshStandardMaterial({color:'#9d8560',roughness:.47,metalness:.55});
 const black=new THREE.MeshStandardMaterial({color:'#252b2c',roughness:.4,metalness:.35});
 const seal=new THREE.MeshStandardMaterial({color:'#504b43',roughness:1});
 [normalWood,entryFinish,frameFinish,bronze,black,seal].forEach(m=>{m.color.convertSRGBToLinear();options.shade(m);});
 const h=2.1,overlap=.022,leafBottom=.012,leafTop=2.078;
 function clone(base){const m=base.clone();m.onBeforeCompile=base.onBeforeCompile;m.customProgramCacheKey=base.customProgramCacheKey;return m;}
 function box(parent,x,y,z,w,height,d,material){const mesh=new THREE.Mesh(new THREE.BoxGeometry(w,height,d),material);mesh.position.set(x,y,z);mesh.castShadow=true;mesh.receiveShadow=true;parent.add(mesh);return mesh;}
 function leaf(item,parent,left,right,depth,isEntry){
  const width=right-left,cx=(left+right)/2,mat=isEntry?item.materials.entry:item.materials.wood;
  box(parent,cx,(leafBottom+leafTop)/2,0,width,leafTop-leafBottom,depth,mat);
  if(isEntry){
   // Restrained walnut-coloured slab, bronze perimeter and two-sided smart lock.
   for(const face of [-1,1]){
    const z=face*(depth/2+.004);
    box(parent,cx,.99,z,width-.13,1.86,.009,mat);
    for(const x of [left+.085,right-.085])box(parent,x,1.045,z+face*.006,.009,1.83,.004,item.materials.bronze);
    box(parent,cx,1.925,z+face*.006,width-.17,.009,.004,item.materials.bronze);
    const lockX=item.hingeSide==='left'?right-.115:left+.115;
    box(parent,lockX,1.12,z+face*.016,.052,.32,.028,item.materials.black);
    box(parent,lockX,1.12,z+face*.055,.022,.21,.03,item.materials.bronze);
    box(parent,cx,1.51,z+face*.009,.018,.018,.012,item.materials.bronze);
   }
  }else{
   // Flat panels avoid the oversized raised rectangles of the earlier doors.
   for(const face of [-1,1]){
    const z=face*(depth/2+.003);
    box(parent,cx,1.05,z,width-.12,1.87,.005,mat);
    const handleX=item.hingeSide==='left'?right-.105:left+.105;
    box(parent,handleX,1.015,z+face*.017,.033,.13,.022,item.materials.bronze);
    box(parent,handleX+(item.hingeSide==='left'?-.035:.035),1.025,z+face*.044,.105,.022,.032,item.materials.black);
   }
  }
 }
 function add(config){
  const item={...config,open:!config.entry,type:config.allowSliding&&(config.defaultType||options.defaultType)==='sliding'?'sliding':'hinged',transparent:false};
  item.width=item.end-item.start;
  item.materials={wood:clone(normalWood),entry:clone(entryFinish),frame:clone(config.entry?entryFinish:frameFinish),bronze:clone(bronze),black:clone(black),seal:clone(seal)};for(const m of Object.values(item.materials)){m.userData.houseRoom=config.id==='entry'?'dining':config.id;m.userData.houseReflectionStrength=1;}
  const container=item.container=new THREE.Group();container.position.set(config.axis==='x'?config.start:config.fixed,0,config.axis==='x'?config.fixed:config.start);container.rotation.y=config.axis==='z'?-Math.PI/2:0;group.add(container);
  const W=item.width,depth=config.depth;
  // At the entrance the perpendicular kitchen wall continues 80 mm into the
  // nominal opening. Fit the assembly to its exposed return, not inside it.
  let revealStart=0;
  if(config.entry){options.root.updateMatrixWorld(true);const inverse=container.matrixWorld.clone().invert();for(const wall of options.walls){if(wall.userData.surface!=='wall')continue;wall.geometry.computeBoundingBox();const b=wall.geometry.boundingBox.clone().applyMatrix4(wall.matrixWorld).applyMatrix4(inverse);if(b.min.y<2&&b.max.y>.1&&b.min.z<depth/2&&b.max.z>-depth/2&&b.min.x<.002&&b.max.x>0&&b.max.x<W*.25)revealStart=Math.max(revealStart,b.max.x+.002);}}
  item.revealStart=revealStart;
  // Jambs cover the raw opening. The leaf overlaps their stops by 22 mm.
  const leftJamb=.032,rightJamb=.032;
  const hingedFrame=item.hingedFrame=new THREE.Group();container.add(hingedFrame);
  for(const [x,jamb] of [[revealStart+leftJamb/2,leftJamb],[W-rightJamb/2,rightJamb]]){
   box(hingedFrame,x,1.04,0,jamb,2.044,depth+.004,item.materials.frame);
   for(const face of [-1,1])box(hingedFrame,x+(config.entry&&x<W/2?.004:0),1.035,face*(depth/2+.008),.04,2.07,.012,item.materials.frame);
  }
  box(hingedFrame,(W+revealStart)/2,2.081,0,W-revealStart,.038,depth+.004,item.materials.frame);
  for(const face of [-1,1])box(hingedFrame,(W+revealStart)/2,2.09,face*(depth/2+.008),W-revealStart+(config.entry?0:.008),.04,.012,item.materials.frame);
  box(hingedFrame,(W+revealStart)/2,.009,0,W-revealStart,.018,depth+.016,item.materials.bronze);
  const hinged=item.hinged=new THREE.Group();container.add(hinged);
  const pivot=item.hinge=new THREE.Group();const hingeLeft=config.hingeSide==='left',leafLeft=revealStart+leftJamb-overlap,leafRight=W-rightJamb+overlap;
  // A concealed offset pivot keeps the bedroom leaf at its existing wall-parking axis.
  const normal=config.pivotNormal||(config.parkingAxis===undefined?0:Math.sign(-config.angle*(hingeLeft?1:-1))*.115);
  const pivotInset=config.entry?.036:item.sideWall===undefined?0:.068;pivot.position.x=config.parkingAxis===undefined?(hingeLeft?leafLeft+pivotInset:leafRight-pivotInset):config.parkingAxis-config.start+normal*Math.sin(config.angle);hinged.add(pivot);
  // Offset hinges retain the exact closed leaf / opening. The normal offset
  // lets a 180-degree kitchen door park outside the existing wall thickness.
  pivot.position.z=normal;const carrier=normal?new THREE.Group():pivot;if(normal){carrier.position.z=-normal;pivot.add(carrier);}
  leaf(item,carrier,leafLeft-pivot.position.x,leafRight-pivot.position.x,.048,config.entry);
  item.hingedSegments=[{parent:carrier,a:leafLeft-pivot.position.x,b:leafRight-pivot.position.x,z:0}];
  // Swing-clear hinges join the authored offset axis to both jamb and leaf.
  // Retain the proven closed opening and wall-parking pose, rather than letting
  // an invisible remote pivot make the open slab float beside its frame.
  const hingeHardware=item.hingeHardware=new THREE.Group();hinged.add(hingeHardware);
  const hingeX=hingeLeft?leafLeft:leafRight,jambX=hingeLeft?revealStart+leftJamb/2:W-rightJamb/2;
  const hingeSide=normal?Math.sign(normal):Math.sign(-config.angle*(hingeLeft?1:-1)),faceZ=hingeSide*(depth/2+.020),leafZ=(normal?hingeSide:-hingeSide)*.026;
  item.connections=[];
  const leafPin=new THREE.Vector3(hingeX-pivot.position.x+(hingeLeft?.012:-.012),0,leafZ-normal),framePin=new THREE.Vector3(jambX,0,faceZ);
  const leafPoint=progress=>leafPin.clone().applyAxisAngle(new THREE.Vector3(0,1,0),progress*config.angle).add(pivot.position);
  let reach=0;for(let i=0;i<=24;i++)reach=Math.max(reach,leafPoint(i/24).distanceTo(framePin));const linkLength=Math.max(.028,reach/2+.009);
  item.hingeLinkage={framePin,leafPin,leafPoint,linkLength,side:hingeSide,hardware:hingeHardware};
  function hingeBar(y){const m=box(hingeHardware,0,y,0,1,.012,.009,item.materials.bronze);m.name='articulated hinge arm';m.userData.doorHardware=true;return m;}
  function hingePin(y){const m=new THREE.Mesh(new THREE.CylinderGeometry(.007,.007,.064,12),item.materials.bronze);m.position.y=y;m.name='articulated hinge pin';m.userData.doorHardware=true;hingeHardware.add(m);return m;}
  for(const y of [.25,1.045,1.84]){
   const fixedPlate=box(hingeHardware,jambX,y,faceZ,.026,.082,.012,item.materials.bronze);fixedPlate.name='hinge jamb plate';fixedPlate.userData.doorHardware=true;
   const barrel=hingePin(y);barrel.position.x=jambX;barrel.position.z=faceZ;
   const fixedArm=hingeBar(y-.018),movingArm=hingeBar(y+.018),elbowPin=hingePin(y),leafBarrel=hingePin(y);
   const movingPlate=box(hingeHardware,0,y,0,.028,.082,.008,item.materials.bronze);movingPlate.name='hinge leaf plate';movingPlate.userData.doorHardware=true;
   item.connections.push({fixedPlate,fixedArm,barrel,movingArm,elbowPin,leafBarrel,movingPlate,y,hingeX,jambX,faceZ,leafZ});
  }
  const sliding=item.sliding=new THREE.Group();container.add(sliding);
  const run=(W-.056)/2,panelWidth=run+.02,outside=config.outside||1;
  item.closedPositions=[.028,.028+run-.02];
  item.parkPosition=config.stack==='left'?-panelWidth-.04:W+.04;
  item.panels=[];
  for(let i=0;i<2;i++){
   const panel=new THREE.Group();panel.position.set(item.closedPositions[i],0,outside*(depth/2+.0535+i*.035));sliding.add(panel);
   box(panel,panelWidth/2,(leafTop+.001)/2,0,panelWidth,leafTop-.001,.022,item.materials.wood);
   for(const face of [-1,1])box(panel,config.stack==='left'?panelWidth-.055:.055,1.02,face*.014,.024,.17,.006,item.materials.bronze);
   // Two suspended trolleys per leaf engage the overhead double track.
   for(const x of [panelWidth*.2,panelWidth*.8]){
    box(panel,x,2.103,0,.008,.05,.008,item.materials.bronze).userData.suspension=true;
    const roller=new THREE.Mesh(new THREE.CylinderGeometry(.011,.011,.012,12),item.materials.black);roller.rotation.x=Math.PI/2;roller.position.set(x,2.134,0);roller.castShadow=true;roller.receiveShadow=true;roller.userData.suspension=true;panel.add(roller);
   }
   item.panels.push(panel);
  }
  const railStart=Math.min(-.045,item.parkPosition-.035),railEnd=Math.max(W+.045,item.parkPosition+panelWidth+.035);
  // Sliding doors use a flush reveal, slim architrave and enclosed double track.
  // There is no hinged stop or raised threshold in the sliding installation.
  const slidingFrame=item.slidingFrame=new THREE.Group();container.add(slidingFrame);
  for(const x of [.017,W-.017]){
   box(slidingFrame,x,1.039,0,.034,2.078,depth+.006,item.materials.frame);
   for(const face of [-1,1])box(slidingFrame,x,1.039,face*(depth/2+.008),.046,2.078,.012,item.materials.frame);
  }
  box(slidingFrame,W/2,2.089,0,W,.022,depth+.006,item.materials.frame);
  for(const face of [-1,1])box(slidingFrame,W/2,2.097,face*(depth/2+.008),W+.012,.038,.012,item.materials.frame);
  const railCenter=(railStart+railEnd)/2,railLength=railEnd-railStart,railZ=outside*(depth/2+.076);
  // The cover fits between the side cheeks and the end caps. Their outer top
  // faces previously coincided, so camera motion alternated between two faces.
  box(slidingFrame,railCenter,2.163,railZ,railLength-.02,.018,.080,item.materials.frame);
  for(const face of [-1,1])box(slidingFrame,railCenter,2.14,railZ+face*.044,railLength-.02,.064,.008,item.materials.frame);
  for(const x of [railStart+.005,railEnd-.005])box(slidingFrame,x,2.14,railZ,.01,.064,.096,item.materials.frame);
  for(let i=0;i<2;i++)box(slidingFrame,railCenter,2.119,outside*(depth/2+.0535+i*.035),railLength-.02,.01,.014,item.materials.black);
  for(const x of [railStart+.09,railCenter,railEnd-.09])box(slidingFrame,x,2.15,outside*(depth/2+.018),.04,.032,.046,item.materials.frame);
  // Discrete low anti-sway cheeks guide each track, without a continuous floor rail.
  const guides=item.stack==='left'?[-.09,.045,W-.08]:[.08,W-.045,W+.09];
  for(const x of guides)for(let i=0;i<2;i++)for(const face of [-1,1])box(slidingFrame,x,.012,outside*(depth/2+.0535+i*.035)+face*.016,.026,.024,.004,item.materials.black);
  item.panelWidth=panelWidth;
  const plan=new THREE.Group();plan.position.copy(container.position);plan.rotation.copy(container.rotation);planGroup.add(plan);
  item.plan=new THREE.LineSegments(new THREE.BufferGeometry(),planMaterial);item.plan.renderOrder=4;plan.add(item.plan);items.push(item);
 }
 // Retain the bedroom pivot axes with the narrow, full-wrap frame.
 options.configs.forEach(add);
 let liveSegments=[];
 function pose(item,progress=item.open?1:0){
  item.hinged.visible=item.type==='hinged';item.sliding.visible=item.type==='sliding';item.hinge.rotation.y=progress*item.angle;
  item.hingedFrame.visible=item.type==='hinged';item.slidingFrame.visible=item.type==='sliding';
  // Keep one elbow branch throughout the sweep; choosing by world Z can flip it.
  if(item.hingeLinkage){const {framePin:a,leafPoint,linkLength:L,side}=item.hingeLinkage,c=leafPoint(progress),dx=c.x-a.x,dz=c.z-a.z,d=Math.hypot(dx,dz),h=Math.sqrt(Math.max(0,L*L-d*d/4)),perp=d>1e-6?new THREE.Vector3(-dz/d,0,dx/d):new THREE.Vector3(0,0,side),mid=a.clone().add(c).multiplyScalar(.5),one=mid.clone().addScaledVector(perp,h),two=mid.clone().addScaledVector(perp,-h),e=side*(item.hingeSide==='left'?1:-1)>0?one:two;
   const arm=(mesh,p,q)=>{mesh.position.x=(p.x+q.x)/2;mesh.position.z=(p.z+q.z)/2;mesh.scale.x=p.distanceTo(q);mesh.rotation.y=-Math.atan2(q.z-p.z,q.x-p.x);};
   for(const joint of item.connections){arm(joint.fixedArm,a,e);arm(joint.movingArm,e,c);joint.elbowPin.position.x=e.x;joint.elbowPin.position.z=e.z;joint.leafBarrel.position.x=c.x;joint.leafBarrel.position.z=c.z;joint.movingPlate.position.x=c.x;joint.movingPlate.position.z=c.z;joint.movingPlate.rotation.y=item.angle*progress;}
  }
  item.panels.forEach((panel,i)=>panel.position.x=THREE.MathUtils.lerp(item.closedPositions[i],item.parkPosition,progress));
  const points=[],line=(a,b)=>points.push(new THREE.Vector3(a[0],.2,a[1]),new THREE.Vector3(b[0],.2,b[1]));
  if(item.type==='sliding'){
   for(const panel of item.panels){const a=panel.position.x,z=panel.position.z,w=item.panelWidth;line([a,z-.011],[a+w,z-.011]);line([a+w,z-.011],[a+w,z+.011]);line([a+w,z+.011],[a,z+.011]);line([a,z+.011],[a,z-.011]);}
   const z=item.outside*(item.depth/2+.076);line([Math.min(-.045,item.parkPosition-.035),z],[Math.max(item.width+.045,item.parkPosition+item.panelWidth+.035),z]);
  }else{
   const shape=item.hingedSegments[0],tip=item.hingeSide==='left'?shape.b:shape.a;
   const point=t=>{const a=t*item.angle,offset=shape.parent===item.hinge?0:shape.parent.position.z;return [item.hinge.position.x+tip*Math.cos(a)+offset*Math.sin(a),item.hinge.position.z-tip*Math.sin(a)+offset*Math.cos(a)];};
   for(let i=1;i<=30;i++)line(point((i-1)/30),point(i/30));line([item.hinge.position.x,item.hinge.position.z],point(progress));
  }
  item.plan.geometry.dispose();item.plan.geometry=new THREE.BufferGeometry().setFromPoints(points);
 }
 function updateSegments(){
  for(const item of items)pose(item);options.root.updateMatrixWorld(true);liveSegments=[];
  for(const item of items){const descriptions=item.type==='hinged'?item.hingedSegments:item.panels.map(panel=>({parent:panel,a:0,b:item.panelWidth,z:0}));for(const shape of descriptions){const a=new THREE.Vector3(shape.a,0,shape.z).applyMatrix4(shape.parent.matrixWorld),b=new THREE.Vector3(shape.b,0,shape.z).applyMatrix4(shape.parent.matrixWorld);liveSegments.push({id:item.id,a,b,radius:item.type==='sliding'?.184:.194});}}
  segments.value.forEach((v,i)=>{const s=liveSegments[i];if(s)v.set(s.a.x,s.a.z,s.b.x,s.b.z);else v.set(1000,1000,1000,1000);});options.renderer.shadowMap.needsUpdate=true;
 }
 function sync(){
  for(const item of items){
   const row=document.querySelector('[data-door-row="'+item.id+'"]'),button=row.querySelector('[data-door]');button.textContent=item.open?'关闭':'打开';button.setAttribute('aria-pressed',String(item.open));row.querySelector('input').checked=item.transparent;
   const select=row.querySelector('select');if(select)select.value=item.type;
   for(const [key,m] of Object.entries(item.materials)){m.transparent=item.transparent;m.opacity=item.transparent?(key==='frame'?.38:key==='black'||key==='bronze'?.5:.16):1;m.depthWrite=!item.transparent;m.needsUpdate=true;}
  }
  const all=document.getElementById('transparentAllDoors');all.checked=items.every(i=>i.transparent);all.indeterminate=!all.checked&&items.some(i=>i.transparent);updateSegments();
 }
 for(const item of items){
  const row=document.createElement('div');row.className='door-row';row.dataset.doorRow=item.id;
  const head=document.createElement('div');head.className='door-row-head';const name=document.createElement('span');name.textContent=item.name;const button=document.createElement('button');button.className='door-button';button.dataset.door=item.id;button.onclick=()=>{item.open=!item.open;sync();};head.append(name,button);row.appendChild(head);
  const controls=document.createElement('div');controls.className='door-row-controls';
  if(item.allowSliding){const select=document.createElement('select');select.setAttribute('aria-label',item.name+'形式');for(const [value,label] of [['hinged','平开门'],['sliding','房外单侧吊轨']]){const option=document.createElement('option');option.value=value;option.textContent=label;select.appendChild(option);}select.onchange=()=>{item.type=select.value;sync();};controls.appendChild(select);}else{const style=document.createElement('span');style.className='door-style';style.textContent=item.entry?'深木色 · 古铜五金':Math.abs(item.angle)>Math.PI*.75?'窄边全包 · 沿墙180°':'窄边全包 · 贴墙90°';controls.appendChild(style);}
  const label=document.createElement('label');label.className='door-transparent';const checkbox=document.createElement('input');checkbox.type='checkbox';checkbox.setAttribute('aria-label',item.name+'透明显示');checkbox.onchange=()=>{item.transparent=checkbox.checked;sync();};label.append(checkbox,document.createTextNode('透明'));controls.appendChild(label);row.appendChild(controls);document.getElementById('doorList').appendChild(row);
 }
 document.getElementById('openAllDoors').onclick=()=>{items.forEach(i=>i.open=true);sync();};document.getElementById('closeAllDoors').onclick=()=>{items.forEach(i=>i.open=false);sync();};document.getElementById('transparentAllDoors').onchange=e=>{items.forEach(i=>i.transparent=e.target.checked);sync();};sync();
 function validateClosed(){
  const previous=items.map(i=>i.open);items.forEach(i=>{i.open=false;pose(i);});options.root.updateMatrixWorld(true);
  const visible=object=>{for(let node=object;node&&node!==group;node=node.parent)if(!node.visible)return false;return true;};
  const ray=new THREE.Raycaster(),results=[];for(const item of items){let misses=0,total=0;const examples=[];for(let u=0;u<=30;u++)for(let v=0;v<=45;v++){const x=.004+(item.width-.008)*u/30,y=.004+(h-.008)*v/45,origin=new THREE.Vector3(x,y,-.32).applyMatrix4(item.container.matrixWorld),direction=new THREE.Vector3(0,0,1).transformDirection(item.container.matrixWorld);ray.set(origin,direction);ray.far=.7;const hits=ray.intersectObjects(item.entry?[item.container,...(options.walls||[])]:[item.container],true).filter(hit=>visible(hit.object));total++;if(!hits.length){misses++;if(examples.length<3)examples.push([x,y]);}}results.push({id:item.id,type:item.type,rays:total,gaps:misses,examples});}
  items.forEach((item,i)=>item.open=previous[i]);updateSegments();return results;
 }
 function validateMotion(){
  const previous=items.map(item=>({type:item.type,open:item.open})),results=[];
  options.root.updateMatrixWorld(true);
  const boxFor=object=>new THREE.Box3().setFromObject(object).expandByScalar(-.0005);
  const walls=(options.walls||[]).filter(mesh=>mesh.userData.surface==='wall').map(mesh=>({id:'wall-'+mesh.userData.bakeId,box:boxFor(mesh)}));
  // Hanger trolleys deliberately engage the overhead rail; test the door bodies.
  const meshBoxes=object=>{const list=[];object.traverse(mesh=>{if(mesh.isMesh&&!mesh.userData.suspension)list.push(boxFor(mesh));});return list;};
  const bodyBoxes=item=>item.type==='hinged'?meshBoxes(item.hinge):item.panels.flatMap(meshBoxes);
  const inverse=options.root.matrixWorld.clone().invert();
  for(const target of items.filter(item=>item.allowSliding)){
   target.type='sliding';const collisions=new Set(),envelopeCollisions=new Set(),sweep=new THREE.Box3(),otherSweeps={};let samples=0,outside=true;
   const room=options.rooms.find(room=>room.id===target.id);
   for(let step=0;step<=24;step++){
    pose(target,step/24);options.root.updateMatrixWorld(true);const moving=bodyBoxes(target);
    for(const panel of target.panels){const b=boxFor(panel).applyMatrix4(inverse);if(!(b.max.x<=room.x||b.min.x>=room.x+room.w||b.max.z<=room.z||b.min.z>=room.z+room.d))outside=false;}
    for(const b of moving){sweep.union(b);for(const wall of walls)if(b.intersectsBox(wall.box))collisions.add(wall.id);for(const other of items)for(const frame of meshBoxes(other.type==='hinged'?other.hingedFrame:other.slidingFrame))if(b.intersectsBox(frame))collisions.add(other.id+'-frame');}
    for(const other of items){if(other===target)continue;for(const type of other.allowSliding?['hinged','sliding']:['hinged']){other.type=type;const key=other.id+'-'+type;if(!otherSweeps[key])otherSweeps[key]=new THREE.Box3();for(let otherStep=0;otherStep<=24;otherStep++){pose(other,otherStep/24);options.root.updateMatrixWorld(true);const obstacles=bodyBoxes(other);for(const b of obstacles)otherSweeps[key].union(b);samples++;if(moving.some(a=>obstacles.some(b=>a.intersectsBox(b))))collisions.add(key);}}}
   }
   for(const wall of walls)if(sweep.intersectsBox(wall.box))envelopeCollisions.add(wall.id);for(const [key,b] of Object.entries(otherSweeps))if(sweep.intersectsBox(b))envelopeCollisions.add(key);
   results.push({id:target.id,pathSteps:25,otherDoorStates:samples,outsideRoom:outside,stackSide:target.stack,collisions:[...collisions],sweepEnvelopeCollisions:[...envelopeCollisions]});
  }
  items.forEach((item,i)=>Object.assign(item,previous[i]));updateSegments();return results;
 }
 function validateFurnishings(furnishings){
  const previous=items.map(i=>({type:i.type,open:i.open})),results=[];options.root.updateMatrixWorld(true);
  const obstaclesFor=(id,type)=>(typeof furnishings==='function'?furnishings(id,type):furnishings).map(f=>({id:f.id,box:new THREE.Box3(new THREE.Vector3().fromArray(f.min),new THREE.Vector3().fromArray(f.max)).applyMatrix4(options.root.matrixWorld).expandByScalar(-.002)}));
  // A rotating leaf's axis-aligned envelope includes an empty triangle. Use
  // its oriented footprint to avoid reporting furniture in that empty area.
  const intersects=(m,obstacle)=>{const b=new THREE.Box3().setFromObject(m).expandByScalar(-.001);if(!b.intersectsBox(obstacle))return false;m.geometry.computeBoundingBox();const q=m.geometry.boundingBox,p=[[q.min.x,q.min.z],[q.max.x,q.min.z],[q.max.x,q.max.z],[q.min.x,q.max.z]].map(([x,z])=>new THREE.Vector3(x,0,z).applyMatrix4(m.matrixWorld)),r=[[obstacle.min.x,obstacle.min.z],[obstacle.max.x,obstacle.min.z],[obstacle.max.x,obstacle.max.z],[obstacle.min.x,obstacle.max.z]],axes=[[1,0],[0,1]];for(let i=0;i<2;i++)axes.push([p[i+1].z-p[i].z,p[i].x-p[i+1].x]);return axes.every(([x,z])=>{const a=p.map(v=>v.x*x+v.z*z),b=r.map(v=>v[0]*x+v[1]*z);return Math.min(Math.max(...a),Math.max(...b))-Math.max(Math.min(...a),Math.min(...b))>.001*Math.hypot(x,z);});};
  try{for(const item of items)for(const type of item.allowSliding?['sliding','hinged']:['hinged']){item.type=type;const collisions=new Set(),obstacles=obstaclesFor(item.id,type);for(let step=0;step<=24;step++){pose(item,step/24);options.root.updateMatrixWorld(true);const moving=type==='hinged'?[item.hinge]:item.panels;for(const parent of moving)parent.traverse(m=>{if(!m.isMesh||m.userData.suspension)return;for(const f of obstacles)if(intersects(m,f.box))collisions.add(f.id);});}results.push({door:item.id,type,steps:25,collisions:[...collisions]});}}
  finally{items.forEach((item,i)=>Object.assign(item,previous[i]));updateSegments();}return results;
 }
 function restoreDoorSettings(data){if(!Array.isArray(data))return;for(const v of data){const item=items.find(i=>i.id===v?.id);if(!item)continue;if(typeof v.open==='boolean')item.open=v.open;if(typeof v.transparent==='boolean')item.transparent=v.transparent;if(item.allowSliding&&['hinged','sliding'].includes(v.type))item.type=v.type;}sync();}
 return {segments,validateFurnishings,restore:restoreDoorSettings,update(mode){group.visible=mode!=='plan';planGroup.visible=mode==='plan';},validateClosed,validateMotion,clearAt(x,z){for(const s of liveSegments){const dx=s.b.x-s.a.x,dz=s.b.z-s.a.z,t=THREE.MathUtils.clamp(((x-s.a.x)*dx+(z-s.a.z)*dz)/(dx*dx+dz*dz),0,1);if(Math.hypot(x-s.a.x-t*dx,z-s.a.z-t*dz)<s.radius)return false;}return true;},get diagnostics(){return items.map(item=>({id:item.id,name:item.name,open:item.open,type:item.type,frame:item.type==='sliding'?'suspended-double-track':'narrow-full-wrap',frameFaceWidth:item.type==='hinged'?.04:.046,floorTrack:false,overheadHangers:item.type==='sliding'?4:0,raisedThreshold:item.type==='hinged',transparent:item.transparent,angle:item.hinge.rotation.y,hingeSide:item.hingeSide,hinge:new THREE.Vector3().setFromMatrixPosition(item.hinge.matrixWorld).toArray(),opening:[item.start,item.end],effectiveOpening:[item.start+item.revealStart,item.end],returnInset:item.revealStart,wallClearance:item.parkingWall?null:item.sideWall===undefined?null:.054,parkingWall:item.parkingWall||null,parkingAngle:Math.abs(item.angle)*180/Math.PI,leafFrameOverlap:overlap,slidingAllowed:!!item.allowSliding,mountedOutside:!!item.allowSliding,stackSide:item.allowSliding?item.stack:null,panelBounds:item.allowSliding?item.panels.map(panel=>{const b=new THREE.Box3().setFromObject(panel);return {min:b.min.toArray(),max:b.max.toArray()};}):null}));}};
}


function createBuildingGhost(options){
 // Orthogonal reconstruction of the supplied whole-floor sketch. The hatched
 // left end is this apartment; the corridor connects its existing east entry.
 const footprint=[[1.7,0],[6.2,0],[6.2,3],[10.9,3],[10.9,1.2],[11.7,1.2],[11.7,-3.4],[19.5,-3.4],[19.5,1.4],[20.3,1.4],[20.3,3],[25,3],[25,-.7],[29.8,-.7],[29.8,2.8],[31.5,2.8],[31.5,12.5],[0,12.5],[0,2.9],[1.7,2.9]];
 const apartment=[[1.7,0],[6.2,0],[6.2,12.5],[0,12.5],[0,2.9],[1.7,2.9]],partitions=[[[6.2,4.8],[7.6,4.8],[7.6,6],[11.3,6],[11.3,4.9],[20,4.9],[20,6.1],[23.8,6.1],[23.8,8.1],[25,8.1]],[[15.5,4.9],[15.5,12.5]],[[25,-.7],[25,12.5]]];
 const group=new THREE.Group();options.scene.add(group);const outline=footprint.map(p=>new THREE.Vector3(p[0]-3.1,0,p[1]-6.25));const shellMat=new THREE.MeshBasicMaterial({color:'#487b83',transparent:true,opacity:.065,side:THREE.DoubleSide,depthWrite:false,fog:false}),lineMat=new THREE.LineBasicMaterial({color:'#245566',transparent:true,opacity:.72,depthWrite:false,fog:false}),activeMat=new THREE.LineBasicMaterial({color:'#d49c35',transparent:true,opacity:1,depthWrite:false,fog:false});let floor=18,height=3,total=26;
 function rebuild(f,h,n){floor=f;height=h;total=Math.max(n,f);while(group.children.length){const obj=group.children[0];obj.geometry.dispose();group.remove(obj);}const bottom=-(floor-1)*height,top=total*height-(floor-1)*height,vertices=[];function wallRange(low,high){if(high<=low)return;for(let i=0;i<outline.length;i++){const a=outline[i],b=outline[(i+1)%outline.length];vertices.push(a.x,low,a.z,b.x,low,b.z,a.x,high,a.z,b.x,low,b.z,b.x,high,b.z,a.x,high,a.z);}}
  wallRange(bottom,-.2);wallRange(height+.18,top);const geom=new THREE.BufferGeometry();geom.setAttribute('position',new THREE.Float32BufferAttribute(vertices,3));group.add(new THREE.Mesh(geom,shellMat));
  const lines=[];function segment(a,b){lines.push(...a,...b);}for(let level=0;level<=total;level++){const y=bottom+level*height;if(Math.abs(y)<.05||Math.abs(y-height)<.05)continue;for(let i=0;i<outline.length;i++){const a=outline[i],b=outline[(i+1)%outline.length];segment([a.x,y,a.z],[b.x,y,b.z]);}}
  for(const a of outline){segment([a.x,bottom,a.z],[a.x,-.2,a.z]);segment([a.x,height+.18,a.z],[a.x,top,a.z]);}
  // Show the corridor and adjacent homes on the selected floor and at the roof.
  for(const y of [-.16,top])for(const chain of partitions)for(let i=0;i<chain.length-1;i++)segment([chain[i][0]-3.1,y,chain[i][1]-6.25],[chain[i+1][0]-3.1,y,chain[i+1][1]-6.25]);
  const lineGeo=new THREE.BufferGeometry();lineGeo.setAttribute('position',new THREE.Float32BufferAttribute(lines,3));group.add(new THREE.LineSegments(lineGeo,lineMat));
  const level=[];for(let i=0;i<outline.length;i++){const a=outline[i],b=outline[(i+1)%outline.length];level.push(a.x,-.16,a.z,b.x,-.16,b.z);}const levelGeo=new THREE.BufferGeometry();levelGeo.setAttribute('position',new THREE.Float32BufferAttribute(level,3));group.add(new THREE.LineSegments(levelGeo,lineMat));
  const active=[];for(const y of [-.18,height+.16])for(let i=0;i<apartment.length;i++){const a=apartment[i],b=apartment[(i+1)%apartment.length];active.push(a[0]-3.1,y,a[1]-6.25,b[0]-3.1,y,b[1]-6.25);}const activeGeo=new THREE.BufferGeometry();activeGeo.setAttribute('position',new THREE.Float32BufferAttribute(active,3));group.add(new THREE.LineSegments(activeGeo,activeMat));
  const selectedWalls=[];for(const chain of partitions)for(let i=0;i<chain.length-1;i++){const a=chain[i],b=chain[i+1];selectedWalls.push(a[0]-3.1,0,a[1]-6.25,b[0]-3.1,0,b[1]-6.25,a[0]-3.1,2.8,a[1]-6.25,b[0]-3.1,0,b[1]-6.25,b[0]-3.1,2.8,b[1]-6.25,a[0]-3.1,2.8,a[1]-6.25);}const dividerGeo=new THREE.BufferGeometry();dividerGeo.setAttribute('position',new THREE.Float32BufferAttribute(selectedWalls,3));group.add(new THREE.Mesh(dividerGeo,shellMat));
  const shape=new THREE.Shape();footprint.forEach((p,i)=>i?shape.lineTo(p[0]-3.1,p[1]-6.25):shape.moveTo(p[0]-3.1,p[1]-6.25));shape.closePath();const floorGeo=new THREE.ShapeGeometry(shape);floorGeo.rotateX(Math.PI/2);floorGeo.translate(0,-.2,0);group.add(new THREE.Mesh(floorGeo,shellMat));
 }
 return {rebuild,update(mode){group.visible=mode==='orbit'&&document.getElementById('showBuilding').checked;},get bounds(){return new THREE.Box3(new THREE.Vector3(-4,-(floor-1)*height,-10),new THREE.Vector3(29,total*height-(floor-1)*height,7));},get diagnostics(){return {visible:group.visible,floor,storeyHeight:height,totalFloors:total,bottom:-(floor-1)*height,top:total*height-(floor-1)*height,apartmentLocation:'left',footprint:footprint.map(p=>p.slice()),reference:'用户整层示意图'};}};
}

/* Close procedural trim/plant tubes with attached, outward-facing end disks. */
function closeHouseTubeGeometry(g){
 const {path,radialSegments:r,tubularSegments:s}=g.parameters,p=g.attributes.position,n=g.attributes.normal;
 // The UV seam may duplicate vertices, but their positions must be identical.
 for(let row=0;row<=s;row++){const a=row*(r+1),b=a+r;p.setXYZ(b,p.getX(a),p.getY(a),p.getZ(a));}
 const positions=Array.from(p.array),normals=Array.from(n.array),uv=Array.from(g.attributes.uv.array),indices=Array.from(g.index.array);
 for(const end of [0,1]){
  const point=path.getPointAt(end),normal=path.getTangentAt(end).multiplyScalar(end?1:-1),base=positions.length/3;
  positions.push(point.x,point.y,point.z);normals.push(normal.x,normal.y,normal.z);uv.push(.5,.5);
  for(let j=0;j<r;j++){const i=end*s*(r+1)+j;positions.push(p.getX(i),p.getY(i),p.getZ(i));normals.push(normal.x,normal.y,normal.z);uv.push(.5+.5*Math.cos(j/r*Math.PI*2),.5+.5*Math.sin(j/r*Math.PI*2));}
  for(let j=0;j<r;j++){
   const a=base+1+j,b=base+1+(j+1)%r,va=new THREE.Vector3().fromArray(positions,a*3).sub(point),vb=new THREE.Vector3().fromArray(positions,b*3).sub(point);
   indices.push(base,...(va.cross(vb).dot(normal)>0?[a,b]:[b,a]));
  }
 }
 g.setAttribute('position',new THREE.Float32BufferAttribute(positions,3));g.setAttribute('normal',new THREE.Float32BufferAttribute(normals,3));g.setAttribute('uv',new THREE.Float32BufferAttribute(uv,2));g.setIndex(indices);return g;
}

/* Optional furnishings. Architecture, door openings and the structural bake remain unchanged. */
function createHouseDecor(options) {
 'use strict';
 const {root,renderer,rooms,finishes}=options,$=id=>document.getElementById(id);
 const group=new THREE.Group();group.name='家装预设 A';root.add(group);group.visible=false;
 const layers={},materials={},geometries={},items=[],blockers=[],glowing=[];
 let preset='bare',built=false,bareFinishes=null,aFinishes=null,mode='orbit',currentItem=null,parts=0;
 const clone=v=>JSON.parse(JSON.stringify(v));
 const palette={wall:{color:'#e7dfd2',material:'paint'},ceiling:{color:'#f3eee4',material:'paint'},floor:{color:'#b08c67',material:'parquet'}};
 const barePalette={wall:{color:'#b8b6ae',material:'concrete'},ceiling:{color:'#c5c2b9',material:'concrete'},floor:{color:'#a29f96',material:'concrete'}};
 const placements=[],mounting=[],shifts={},tvItems=new Set(['tv-console','television','tv-console-accessories']);
 let tvOffset=0;
 const studySlidingOffset=.13;
 const wallFace=(id,axis,side)=>{const wall=options.planLayout.walls.find(w=>w.id===id);return wall.a[axis]+side*wall.t/2;};
 function boundsOf(meshes){root.updateMatrixWorld(true);const b=new THREE.Box3();for(const m of meshes)b.union(new THREE.Box3().setFromObject(m));return b.applyMatrix4(root.matrixWorld.clone().invert());}
 function translateParts(meshes,delta){
  root.updateMatrixWorld(true);const origin=root.localToWorld(new THREE.Vector3()),worldDelta=root.localToWorld(new THREE.Vector3(...delta)).sub(origin);
  for(const m of meshes){const p=m.getWorldPosition(new THREE.Vector3()).add(worldDelta);m.position.copy(m.parent.worldToLocal(p));}root.updateMatrixWorld(true);
 }
 function fitItem(id,meshes){
  const rules={
   'living-sofa':[['bath-north',2,'max',-1]],'tv-console':[['study-south',2,'min',1],['study-west',0,'min',1]],'dining-sideboard':[['east',0,'max',-1]],fridge:[['east',0,'max',-1]],
   'kitchen-east-cabinets':[['east',0,'max',-1]],'kitchen-north-cabinets':[['kitchen-north',2,'min',1]],
   'kitchen-upper-cabinets':[['east',0,'max',-1]],'kitchen-hood':[['east',0,'max',-1]],
   'study-desk':[['study-west',0,'min',1]],'bath-vanity':[['bath-south',2,'max',-1]],toilet:[['bath-north',2,'min',1]],'bath-shower-detail':[['bath-north',2,'min',1],['bath-east',0,'max',-1]],
   'master-bed':[['west',0,'min',1]],'second-bed':[['east',0,'max',-1]],
   'master-wardrobe':[['bath-south',2,'min',1],['west',0,'min',1]],'second-wardrobe':[['storage-south',2,'min',1],['east',0,'max',-1]],
   'master-nightstand':[['west',0,'min',1]],'second-nightstand':[['east',0,'max',-1]],
   'balcony-laundry':[['balcony-east',0,'max',-1]],'balcony-vanity':[['balcony-east',0,'max',-1]]
  };
  const floor=['living-sofa','coffee-table','tv-console','dining-table','dining-sideboard','fridge','kitchen-east-cabinets','kitchen-north-cabinets','study-desk','study-chair','toilet','master-bed','second-bed','master-wardrobe','second-wardrobe','master-nightstand','second-nightstand','bath-shower-detail','balcony-laundry','balcony-vanity'].includes(id)||id.startsWith('chair-')||id.startsWith('storage-rack-');
  const delta=[0,0,0],b=boundsOf(meshes),support=id==='coffee-table'?.025:.0015;
  if(floor)delta[1]=support-b.min.y;
  if(id==='television'){delta[1]=items.find(i=>i.id==='tv-console').max[1]-b.min.y;delta[0]=shifts['tv-console'][0];delta[2]=shifts['tv-console'][2];}
  for(const [wall,axis,side,sign] of rules[id]||[])delta[axis]=wallFace(wall,axis===2?1:0,sign)-b[side].getComponent(axis);
  translateParts(meshes,delta);shifts[id]=delta;
  const fitted=boundsOf(meshes);
  for(const [wall,axis,side,sign] of rules[id]||[])mounting.push({id,wall,axis,side,gap:Math.abs(fitted[side].getComponent(axis)-wallFace(wall,axis===2?1:0,sign))});
  if(floor)mounting.push({id,support:id==='coffee-table'?'rug':'floor',height:support,gap:fitted.min.y-support});
  return fitted;
 }
 function carry(meshes,id){if(shifts[id])translateParts(meshes,shifts[id]);}
 function televisionOffset(type){return type==='sliding'?studySlidingOffset:0;}
 function updateTelevision(){
  if(!built)return;
  const offset=televisionOffset(options.studyDoorType()),delta=offset-tvOffset;
  if(Math.abs(delta)<1e-10)return;
  for(const kind of ['tv-furniture','tv-wall'])if(layers['living-'+kind])layers['living-'+kind].position.z=offset;
  for(const item of items)if(tvItems.has(item.id)){item.min[2]+=delta;item.max[2]+=delta;}
  for(const item of blockers)if(tvItems.has(item.id)){item.minZ+=delta;item.maxZ+=delta;}
  const mount=mounting.find(m=>m.id==='tv-console'&&m.wall==='study-south');if(mount)mount.gap=offset;
  tvOffset=offset;root.updateMatrixWorld(true);renderer.shadowMap.needsUpdate=true;
 }
 function itemsForDoor(id,type){
  const offset=id==='study'?televisionOffset(type):tvOffset;
  return items.map(item=>{const v=clone(item);if(tvItems.has(v.id)){v.min[2]+=offset-tvOffset;v.max[2]+=offset-tvOffset;}return v;});
 }

 function surfaceTexture(kind) {
  if(geometries['texture-'+kind])return geometries['texture-'+kind];
  const c=document.createElement('canvas');c.width=c.height=512;const ctx=c.getContext('2d');
  ctx.fillStyle='#eeeeee';ctx.fillRect(0,0,512,512);let seed=81;
  const rand=()=>{seed=(seed*1664525+1013904223)>>>0;return seed/4294967296;};
  if(kind==='fabric'||kind==='stripe'){
   for(let y=0;y<512;y++){ctx.fillStyle='rgba(45,45,45,'+(.025+rand()*.075)+')';ctx.fillRect(0,y,512,.65);}
   for(let x=0;x<512;x+=2){ctx.fillStyle='rgba(255,255,255,'+(.08+rand()*.08)+')';ctx.fillRect(x,0,.6,512);}
   if(kind==='stripe')for(let x=0;x<512;x+=24){ctx.fillStyle='rgba(255,255,255,.24)';ctx.fillRect(x,0,1.7,512);ctx.fillStyle='rgba(60,60,60,.09)';ctx.fillRect(x+3,0,1,512);}
  } else if(kind==='wood') {
   for(let y=0;y<512;y++){const v=235+4*Math.sin(y*.07)+2*Math.sin(y*.43);ctx.fillStyle='rgb('+v+','+v+','+v+')';ctx.fillRect(0,y,512,1);}
   for(let i=0;i<420;i++){const y=rand()*512;ctx.strokeStyle='rgba(50,50,50,'+(.018+rand()*.05)+')';ctx.lineWidth=.35+rand()*.45;ctx.beginPath();ctx.moveTo(0,y);ctx.bezierCurveTo(130,y-4,370,y+4,512,y);ctx.stroke();}
  } else if(kind==='stone') {
   for(let i=0;i<5500;i++){const v=180+rand()*50;ctx.fillStyle='rgba('+v+','+v+','+v+',.22)';ctx.fillRect(rand()*512,rand()*512,1+rand()*2,1);}
   for(let i=0;i<7;i++){const y=rand()*512;ctx.strokeStyle='rgba(80,80,80,.055)';ctx.lineWidth=.6;ctx.beginPath();ctx.moveTo(0,y);ctx.bezierCurveTo(160,y+55,340,y-35,512,y+8);ctx.stroke();}
  } else if(kind==='tiles') {
   for(let x=0;x<512;x+=40){ctx.fillStyle='#b9b9b9';ctx.fillRect(x,0,1.5,512);ctx.fillStyle='#fafafa';ctx.fillRect(x+2,0,.7,512);}
   for(let y=0;y<512;y+=256){ctx.fillStyle='#b9b9b9';ctx.fillRect(0,y,512,1.5);}
  }
  const tx=new THREE.CanvasTexture(c);tx.encoding=THREE.sRGBEncoding;tx.wrapS=tx.wrapT=THREE.RepeatWrapping;tx.anisotropy=Math.min(renderer.capabilities.getMaxAnisotropy(),4);
  const relief=tx.clone();relief.encoding=THREE.LinearEncoding;relief.needsUpdate=true;
  geometries['texture-'+kind]={map:tx,bump:relief};return geometries['texture-'+kind];
 }
 function reflections(){
  if(geometries.reflections)return geometries.reflections;
  const faces=[];for(let i=0;i<6;i++){const c=document.createElement('canvas');c.width=c.height=64;const ctx=c.getContext('2d'),g=ctx.createLinearGradient(0,0,0,64);g.addColorStop(0,'#a4afb4');g.addColorStop(.45,'#9ca6a8');g.addColorStop(1,'#665d50');ctx.fillStyle=g;ctx.fillRect(0,0,64,64);const glow=ctx.createRadialGradient(i%2?38:22,20,1,32,28,40);glow.addColorStop(0,'#eee8d8');glow.addColorStop(.3,'#c6c8bd');glow.addColorStop(1,'#7c888b00');ctx.fillStyle=glow;ctx.fillRect(0,0,64,64);faces.push(c);}
  const env=new THREE.CubeTexture(faces);env.encoding=THREE.sRGBEncoding;env.needsUpdate=true;geometries.reflections=env;return env;
 }
 function material(name,room) {
  const key=room+'-'+name;if(materials[key])return materials[key];
  const definitions={wood:['#96704e','wood'],oak:['#bc936b','wood'],cream:['#eee6d8'],white:['#f4f0e7'],navy:['#2e3c4b','stripe'],blue:['#45576d','fabric'],linen:['#c3b8a6','fabric'],mustard:['#b3a05e','fabric'],rug:['#c6bfb1','fabric'],black:['#252b2d'],steel:['#a4aaa7'],orange:['#b95d30'],green:['#617260'],tile:['#c5bfb2','tiles'],stone:['#ddd5c4','stone'],glow:['#fff0d0'],mirror:['#839ba0'],red:['#944e39'],chrome:['#b9bdbb'],seam:['#596975'],ceramic:['#dcd4bf'],brass:['#8d7652'],leaf:['#546b47'],soil:['#403b32'],applianceIvory:['#eeeade']};
  Object.assign(definitions,{porcelain:['#f2f0e9'],applianceWhite:['#f1f0e9'],graphite:['#24282b'],smokeGlass:['#19282d'],showerGlass:['#c5d7d4'],stainless:['#b7bfba'],silicone:['#c9c2b8']});
  const [color,texture]=definitions[name],fabric=['fabric','stripe'].includes(texture),metal=['steel','brass','chrome'].includes(name);const m=new THREE.MeshStandardMaterial({color,roughness:name==='chrome'?.16:metal?.25:name==='mirror'?.13:fabric?.93:texture==='wood'?.46:name==='stone'?.36:name==='ceramic'?.3:.65,metalness:metal?.82:name==='mirror'?.8:0});m.color.convertSRGBToLinear();
  if(texture){const tx=options.assets.maps(texture==='wood'?'wood':fabric?(name==='navy'?'fabric':'fabric_plain'):texture==='stone'?'stone':'none');if(tx){m.map=tx.color;m.normalMap=tx.normal;m.normalScale.set(fabric?(name==='navy'?.12:.035):.15,fabric?(name==='navy'?.12:.035):.15);m.roughnessMap=tx.roughness;}else{const old=surfaceTexture(texture);m.map=old.map;m.bumpMap=old.bump;m.roughnessMap=old.bump;m.bumpScale=.0006;}}
  m.envMap=reflections();m.userData.envStrength=metal?.75:name==='mirror'?.95:fabric?.015:.12;m.envMapIntensity=m.userData.envStrength;
  if(name==='glow'){m.emissive.set('#ffcd80');m.emissiveIntensity=.65;glowing.push(m);}
  if(name==='applianceIvory'){m.roughness=.78;m.metalness=0;m.userData.envStrength=.06;m.userData.houseReflectionStrength=.16;}
  if(name==='porcelain'){m.roughness=.24;m.metalness=0;m.userData.houseReflectionStrength=.3;}
  if(name==='applianceWhite'){m.roughness=.48;m.userData.houseReflectionStrength=.22;}
  if(name==='graphite'){m.roughness=.32;m.userData.houseReflectionStrength=.24;}
  if(name==='silicone'){m.roughness=.9;m.userData.envStrength=.02;m.userData.houseReflectionStrength=.05;}
  if(name==='stainless'){m.roughness=.42;m.metalness=.92;m.userData.envStrength=.75;m.userData.houseReflectionStrength=.8;}
  if(name==='showerGlass'){m.transparent=true;m.opacity=.13;m.depthWrite=false;m.roughness=.08;m.metalness=.08;m.userData.envStrength=.5;m.userData.houseReflectionStrength=.45;}
  if(name==='smokeGlass'){m.roughness=.12;m.userData.houseReflectionStrength=.6;}
  m.userData.houseMaterial=name;options.shade(m,room);materials[key]=m;return m;
 }
 function layer(room,kind='furniture') {
  if(tvItems.has(currentItem?.id))kind='tv-'+kind;
  const key=room+'-'+kind;if(!layers[key]){const g=new THREE.Group();g.name=key;g.userData.layer=kind.replace(/^tv-/,'');group.add(g);layers[key]=g;}return layers[key];
 }
 function shape(type,dimensions) {
  const key=type+dimensions.join(',');if(geometries[key])return geometries[key];let g;
  if(type==='cylinder')g=new THREE.CylinderGeometry(dimensions[0],dimensions[1],dimensions[2],40);
  else if(type==='sphere'||type==='porcelainSphere')g=new THREE.SphereGeometry(dimensions[0],type==='porcelainSphere'?64:20,type==='porcelainSphere'?32:12);
  else if(type==='round'){
   const [w,h,d]=dimensions,r=Math.min(.035,w/5,h/5,d/5),s=new THREE.Shape(),x=-w/2+r,y=-h/2+r,ww=w-2*r,hh=h-2*r,q=Math.min(r,ww/4,hh/4);
   s.moveTo(x+q,y);s.lineTo(x+ww-q,y);s.quadraticCurveTo(x+ww,y,x+ww,y+q);s.lineTo(x+ww,y+hh-q);s.quadraticCurveTo(x+ww,y+hh,x+ww-q,y+hh);s.lineTo(x+q,y+hh);s.quadraticCurveTo(x,y+hh,x,y+hh-q);s.lineTo(x,y+q);s.quadraticCurveTo(x,y,x+q,y);s.closePath();
   g=new THREE.ExtrudeGeometry(s,{depth:Math.max(.001,d-2*r),bevelEnabled:true,bevelThickness:r,bevelSize:r,bevelSegments:4,curveSegments:8,steps:1});g.translate(0,0,-d/2+r);const p=g.attributes.position,n=g.attributes.normal,inner=[w/2-r,h/2-r,d/2-r];for(let i=0;i<p.count;i++){const v=[p.getX(i),p.getY(i),p.getZ(i)],normal=new THREE.Vector3(...v.map((a,j)=>a-THREE.MathUtils.clamp(a,-inner[j],inner[j])));if(normal.lengthSq()>1e-10){normal.normalize();n.setXYZ(i,normal.x,normal.y,normal.z);}}
  } else g=new THREE.BoxGeometry(...dimensions);
  if(type==='box'||type==='round'){const p=g.attributes.position,n=g.attributes.normal,u=g.attributes.uv;for(let i=0;i<p.count;i++){const ax=Math.abs(n.getX(i)),ay=Math.abs(n.getY(i)),az=Math.abs(n.getZ(i));u.setXY(i,(ax>ay&&ax>az?p.getZ(i):p.getX(i))*2,ay>ax&&ay>az?p.getZ(i)*2:p.getY(i)*2);}}
  geometries[key]=g;return g;
 }
 function mesh(room,kind,type,x,y,z,dimensions,name,rotation=0) {
  const m=new THREE.Mesh(shape(type==='sphere'&&name==='porcelain'?'porcelainSphere':type,dimensions),material(name,room));m.position.set(x,y,z);m.rotation.y=rotation;m.castShadow=name!=='glow'&&name!=='mirror';m.receiveShadow=true;layer(room,kind).add(m);parts++;
  if(currentItem)currentItem.meshes.push(m);return m;
 }
 const box=(r,x,y,z,w,h,d,m,k='furniture',angle=0)=>mesh(r,k,'box',x,y,z,[w,h,d],m,angle);
 const round=(r,x,y,z,w,h,d,m,k='furniture',angle=0)=>mesh(r,k,'round',x,y,z,[w,h,d],m,angle);
 const cylinder=(r,x,y,z,rt,rb,h,m,k='furniture')=>mesh(r,k,'cylinder',x,y,z,[rt,rb,h],m);
 function tube(room,points,radius,name,kind='furniture',parent=null){
  const vertices=points.map(p=>new THREE.Vector3(...p)),curve=vertices.length===2?new THREE.LineCurve3(...vertices):new THREE.CatmullRomCurve3(vertices,false,'catmullrom',.1),g=closeHouseTubeGeometry(new THREE.TubeGeometry(curve,Math.max(8,points.length*3),radius,4,false)),m=new THREE.Mesh(g,material(name,room));(parent||layer(room,kind)).add(m);m.castShadow=false;m.receiveShadow=true;parts++;if(currentItem)currentItem.meshes.push(m);return m;
 }
 function piping(room,x,y,z,w,d,name,parent=null){const r=.035,pts=[[-w/2+r,-d/2],[w/2-r,-d/2],[w/2,-d/2+r],[w/2,d/2-r],[w/2-r,d/2],[-w/2+r,d/2],[-w/2,d/2-r],[-w/2,-d/2+r],[-w/2+r,-d/2]];return tube(room,pts.map(([a,b])=>[x+a,y,z+b]),.0022,name,'furniture',parent);}
 function book(room,x,y,z,w,h,d,color,angle=0){box(room,x,y,z,w,h,d,'white','furniture',angle);for(const side of [-1,1])box(room,x,y+side*(h/2+.002),z,w+.012,.005,d+.008,color,'furniture',angle);}
 function plant(room,x,y,z,size=.14){cylinder(room,x,y+size*.45,z,size*.5,size*.4,size*.9,'ceramic');cylinder(room,x,y+size*.9,z,size*.43,size*.43,.008,'soil');for(let i=0;i<5;i++){const angle=i*2.4,tip=[x+Math.cos(angle)*size*.6,y+size*(2.2+i*.12),z+Math.sin(angle)*size*.6];tube(room,[[x,y+size*.8,z],[(x+tip[0])/2,y+size*1.8,(z+tip[2])/2],tip],.003,'leaf');const leaf=mesh(room,'furniture','sphere',...tip,[size*.35],'leaf');leaf.scale.set(.45,1.5,.65);leaf.rotation.z=Math.sin(angle)*.7;}}
 function item(id,room,build,blocking=true) {
  currentItem={id,room,meshes:[]};const replacements={'living-sofa':['sofa',[1.8,0,5.9]],'coffee-table':['coffee',[1.75,0,4.68]],'tv-console':['console',[2.44,0,3.43]],'dining-table':['dining-table',[4.48,0,4.87]],'dining-sideboard':['sideboard',[5.95,0,4.6],-Math.PI/2],'fridge':['fridge',[5.76,0,5.9],Math.PI/2],'kitchen-east-cabinets':['kitchen-east',[5.79,0,1.43],-Math.PI/2],'kitchen-north-cabinets':['kitchen-north',[4.94,0,.4]],'study-desk':['study-desk',[2.25,0,1.63]],'bath-vanity':['vanity',[.55,0,7.91]],'toilet':['toilet',[.47,0,6.86]],'bath-shower-detail':['shower',[1.35,0,6.86]],'balcony-laundry':['laundry-stack',[5.77,0,11.95],Math.PI/2],'balcony-vanity':['balcony-vanity',[5.83,0,11.36],Math.PI/2]},replacement=replacements[id];if(replacement){currentItem.meshes.push(...options.assets.add(replacement[0],layer(room),name=>material(name,room),replacement[1],replacement[2]||0));parts+=currentItem.meshes.length;}else build();root.updateMatrixWorld(true);
  const parents={'tv-console-accessories':'tv-console','dining-sideboard-accessories':'dining-sideboard','study-accessories':'study-desk','master-nightstand-detail':'master-nightstand','second-nightstand-detail':'second-nightstand','bath-vanity-detail':'bath-vanity','kitchen-cookware':'kitchen-east-cabinets','kitchen-sink-accessories':'kitchen-north-cabinets','kitchen-counter-accessories':'kitchen-east-cabinets'};
  if(parents[id])carry(currentItem.meshes,parents[id]);
  const local=fitItem(id,currentItem.meshes);
  items.push({id,room,min:local.min.toArray(),max:local.max.toArray()});
  if(blocking)blockers.push({id,minX:local.min.x,maxX:local.max.x,minZ:local.min.z,maxZ:local.max.z});currentItem=null;
 }
 function contact(room,x,z,w,d) {
  const c=document.createElement('canvas');c.width=c.height=64;const ctx=c.getContext('2d'),gradient=ctx.createRadialGradient(32,32,4,32,32,32);gradient.addColorStop(0,'rgba(19,22,20,.24)');gradient.addColorStop(1,'rgba(19,22,20,0)');ctx.fillStyle=gradient;ctx.fillRect(0,0,64,64);
  const m=new THREE.MeshBasicMaterial({map:new THREE.CanvasTexture(c),transparent:true,depthWrite:false,polygonOffset:true,polygonOffsetFactor:-1});const plane=new THREE.Mesh(new THREE.PlaneGeometry(w*1.3,d*1.3),m);plane.rotation.x=-Math.PI/2;plane.position.set(x,.008,z);layer(room).add(plane);
 }
 function art(room,x,y,z,w,h,angle=0,variant=0) {
  const panel=box(room,x,y,z,w,h,.028,'wood','wall',angle);
  const c=document.createElement('canvas');c.width=256;c.height=320;const ctx=c.getContext('2d');ctx.fillStyle='#e1d7bd';ctx.fillRect(0,0,256,320);
  const colors=['#344c6b','#b46b43','#c3a851','#6e7b69'];
  for(let i=0;i<6;i++){ctx.fillStyle=colors[(i+variant)%4];ctx.fillRect(18+(i%2)*110,18+Math.floor(i/2)*93,98,82);if(i%2===0){ctx.fillStyle='#dbcfb2';ctx.beginPath();ctx.arc(18+(i%2)*110,18+Math.floor(i/2)*93,60,0,Math.PI/2);ctx.fill();}}
  const tx=new THREE.CanvasTexture(c);tx.encoding=THREE.sRGBEncoding;const m=new THREE.MeshBasicMaterial({map:tx,toneMapped:false});const picture=new THREE.Mesh(new THREE.PlaneGeometry(w-.04,h-.04),m);picture.position.copy(panel.position);picture.position.x+=Math.sin(angle)*.018;picture.position.z+=Math.cos(angle)*.018;picture.rotation.y=angle;layer(room,'wall').add(picture);
 }
 function chair(x,z,angle) {
  const room='dining',meshes=options.assets.add('chair',layer(room),name=>material(name,room),[x,0,z],angle);parts+=meshes.length;const id='chair-'+x+'-'+z,bounds=fitItem(id,meshes);items.push({id,room,min:bounds.min.toArray(),max:bounds.max.toArray()});blockers.push({id,minX:bounds.min.x,maxX:bounds.max.x,minZ:bounds.min.z,maxZ:bounds.max.z});
 }
 function bed(room,cx,cz,width,length,angle,headColor) {
  const meshes=options.assets.add(room+'-bed',layer(room),name=>material(name,room),[cx,0,cz],angle);parts+=meshes.length;const b=fitItem(room+'-bed',meshes);items.push({id:room+'-bed',room,min:b.min.toArray(),max:b.max.toArray()});blockers.push({id:room+'-bed',minX:b.min.x,maxX:b.max.x,minZ:b.min.z,maxZ:b.max.z});contact(room,cx,cz,length,width);const west=angle>0,headWall=room==='master'?'west':'east',plane=wallFace(headWall,0,west?1:-1);placements.push({id:room+'-bed',headWall,wallFace:plane,headDirection:west?'west':'east',headGap:west?b.min.x-plane:plane-b.max.x,layout:{head:west?b.min.x:b.max.x,north:b.min.z,south:b.max.z,foot:west?b.max.x:b.min.x}});
 }
 function wardrobe(room,id,cx,cz,width,depth,backWall){
  item(id,room,()=>{currentItem.meshes.push(...options.assets.add(room+'-wardrobe',layer(room),name=>material(name,room),[cx,0,cz]));parts+=currentItem.meshes.length;});const back=items[items.length-1].min[2],plane=wallFace(backWall,1,1);placements.push({id,backWall,wallFace:plane,back,gap:back-plane});
 }
 function assembledItem(id,room,cx,cz,angle,build){
  item(id,room,()=>{build();const assembly=new THREE.Group();assembly.name=id;layer(room).add(assembly);for(const part of currentItem.meshes)assembly.add(part);assembly.position.set(cx,0,cz);assembly.rotation.y=angle;});
 }
 function storageRacks(){
  const north=wallFace('storage-north',1,1),south=wallFace('storage-south',1,-1),east=wallFace('east',0,-1),depth=.23,eastDepth=.26;
  const levels=[.22,.66,1.10,1.54,1.98,2.42],height=2.46;
  function rack(id,wall,cx,cz,width,d,angle,axis,side){
   const first=parts;
   assembledItem(id,'storage',cx,cz,angle,()=>{
    // 24 mm square posts, 18 mm inset boards and shallow steel support beams.
    for(const x of [-width/2+.02,width/2-.02])for(const z of [-d/2+.02,d/2-.02]){
     box('storage',x,1.25,z,.024,2.42,.024,'steel');box('storage',x,.025,z,.036,.024,.036,'black');
     for(const y of [.38,1.26,2.14])box('storage',x,y,z,.029,.055,.029,'steel');
    }
    for(const y of levels){
     box('storage',0,y,0,width-.034,.018,d-.034,'oak');
     for(const z of [-d/2+.016,d/2-.016])box('storage',0,y-.021,z,width-.028,.024,.014,'steel');
     for(const x of [-width/2+.016,width/2-.016])box('storage',x,y-.021,0,.014,.024,d-.028,'steel');
     for(const x of [-width/2+.02,width/2-.02]){
      const bolt=cylinder('storage',x,y-.021,d/2-.006,.004,.004,.004,'black');bolt.rotation.x=Math.PI/2;
     }
    }
    // Adjustment slots and flush wall ties remain inside the rack envelope.
    for(const x of [-width/2+.02,width/2-.02]){
     for(let i=0;i<23;i++)box('storage',x,.14+i*.1,d/2-.007,.004,.014,.002,'black');
     for(const y of [1.25,2.35]){box('storage',x,y,-d/2+.004,.04,.035,.008,'steel');box('storage',x,y+.02,-d/2+.021,.04,.006,.042,'steel');}
    }
   });
   const bounds=items[items.length-1],back=side===1?bounds.min[axis]:bounds.max[axis],plane=wallFace(wall,axis===2?1:0,side);
   placements.push({id,backWall:wall,wallFace:plane,back,gap:side*(back-plane),width,depth:d,height,boardThickness:.018,postWidth:.024,levels:levels.slice(),parts:parts-first});
  }
  // The north rack starts beyond the west door's entire hinged sweep.
  rack('storage-rack-north','storage-north',(5.37+east)/2,north+depth/2,east-5.37,depth,0,2,1);
  rack('storage-rack-east','east',east-eastDepth/2,(north+depth+south-depth)/2,south-north-2*depth,eastDepth,-Math.PI/2,0,-1);
  rack('storage-rack-south','storage-south',(4.65+east)/2,south-depth/2,east-4.65,depth,Math.PI,2,-1);
 }
 function laundry(){
  const east=wallFace('balcony-east',0,-1),depth=.68,cx=east-depth/2,cz=11.95,angle=Math.PI/2;
  item('balcony-laundry','balcony',()=>{});
  const bounds=items[items.length-1],normal=new THREE.Vector3(0,0,-1).applyAxisAngle(new THREE.Vector3(0,1,0),angle);
  placements.push({id:'balcony-laundry',backWall:'balcony-east',wallFace:east,back:bounds.max[0],gap:east-bounds.max[0],facing:'west',frontNormal:normal.toArray(),cabinetWidth:.68,cabinetDepth:depth});
  item('balcony-vanity','balcony',()=>{});
 }
 function build() {
  if(built)return;built=true;
  // Living zone: keep the study sliding-door parking strip clear along z=3.0.
  item('living-sofa','living',()=>{
   round('living',1.8,.24,5.92,2.28,.22,.8,'wood');round('living',1.8,.68,6.27,2.28,.57,.16,'navy');
   for(const x of [.75,2.85])round('living',x,.58,5.92,.18,.42,.83,'navy');
   for(const x of [1.13,1.8,2.47]){round('living',x,.46,5.87,.63,.19,.66,'navy');const back=round('living',x,.73,6.15,.63,.38,.17,'navy');back.rotation.x=-.08;piping('living',x,.557,5.87,.59,.61,'seam');}
   const cushion=round('living',.99,.72,6.0,.36,.34,.12,'mustard');cushion.rotation.z=.16;cushion.rotation.x=-.12;
   const cushion2=round('living',2.55,.72,6.0,.31,.31,.12,'linen');cushion2.rotation.z=-.17;
   for(const x of [.85,2.75])for(const z of [5.65,6.18])cylinder('living',x,.09,z,.016,.012,.18,'steel');
  });contact('living',1.8,5.92,2.3,.85);
  box('living',1.8,.014,4.97,2.55,.022,2.1,'rug');
  item('coffee-table','living',()=>{cylinder('living',1.75,.41,4.68,.41,.41,.04,'oak');cylinder('living',1.75,.386,4.68,.397,.404,.018,'wood');cylinder('living',1.75,.21,4.68,.22,.27,.34,'wood');cylinder('living',1.75,.045,4.68,.3,.3,.035,'black');
   book('living',1.69,.445,4.64,.26,.025,.19,'blue',.1);cylinder('living',1.92,.45,4.78,.048,.043,.06,'ceramic');
  });
  item('tv-console','living',()=>{round('living',2.44,.31,3.43,1.45,.4,.34,'wood');for(let i=0;i<3;i++){const x=1.956+i*.484;box('living',x,.31,3.609,.47,.34,.014,i===1?'oak':'wood');box('living',x,.425,3.624,.11,.006,.012,'brass');}for(const x of [1.86,3.02])cylinder('living',x,.075,3.43,.013,.011,.15,'steel');});
  item('television','living',()=>{round('living',2.44,1.0,3.41,1.3,.76,.048,'black','wall');box('living',2.44,.57,3.44,.32,.065,.16,'black');cylinder('living',2.44,.624,3.43,.026,.026,.08,'black');},false);
  const screenCanvas=document.createElement('canvas');screenCanvas.width=512;screenCanvas.height=288;const sc=screenCanvas.getContext('2d');sc.fillStyle='#26313c';sc.fillRect(0,0,512,288);sc.fillStyle='#d7d1bd';sc.beginPath();sc.arc(185,136,80,0,Math.PI*2);sc.fill();sc.fillStyle='#3c5363';sc.beginPath();sc.arc(205,119,73,0,Math.PI*2);sc.fill();sc.fillStyle='#9aa9ad';for(let i=0;i<4;i++)sc.fillRect(306,105+i*23,135-i*17,4);const screenTexture=new THREE.CanvasTexture(screenCanvas);screenTexture.encoding=THREE.sRGBEncoding;const screen=new THREE.Mesh(new THREE.PlaneGeometry(1.22,.68),new THREE.MeshBasicMaterial({map:screenTexture,toneMapped:false}));screen.position.set(2.44+shifts.television[0],1.0+shifts.television[1],3.436+shifts.television[2]);layer('living','tv-wall').add(screen);
  for(let i=0;i<3;i++)art('living',.85+i*.5,1.85,6.34,.36,.45,Math.PI,i);
  art('living',1.45,1.83,3.0,.35,.52,0,2);
  // Round dining set, separate from the entry-door swept area.
  item('dining-table','dining',()=>{cylinder('dining',4.48,.75,4.87,.58,.58,.065,'oak');cylinder('dining',4.48,.38,4.87,.11,.24,.69,'wood');cylinder('dining',4.48,.04,4.87,.31,.31,.05,'steel');});
  chair(3.65,4.86,-Math.PI/2);chair(5.32,4.86,Math.PI/2);chair(4.48,5.72,0);
  item('dining-sideboard','dining',()=>{box('dining',5.95,.45,4.6,.28,.73,1.06,'wood');box('dining',5.8,.52,4.42,.018,.31,.42,'blue');box('dining',5.8,.33,4.92,.018,.26,.35,'cream');});
  item('fridge','dining',()=>{round('dining',5.76,1.0,5.9,.62,1.98,.68,'steel');box('dining',5.438,1.01,5.9,.014,.012,.66,'black');box('dining',5.429,1.33,5.7,.014,.32,.018,'steel');box('dining',5.44,.1,5.9,.018,.07,.57,'black');});
  options.assets.add('pendant',layer('dining','ceiling'),name=>material(name,'dining'),[4.48,0,4.87]);
  const diningTop=items.find(i=>i.id==='dining-table').max[1];for(const [x,z] of [[4.32,4.82],[4.62,4.95]]){cylinder('dining',x,diningTop+.005,z,.09,.09,.01,'cream');cylinder('dining',x,diningTop+.045,z-.04,.028,.028,.07,'cream');}
  // Kitchen: cabinet modules stop below the north window, leaving the original doorway intact.
  item('kitchen-east-cabinets','kitchen',()=>{box('kitchen',5.79,.46,1.43,.62,.82,2.53,'oak');box('kitchen',5.77,.91,1.43,.67,.055,2.56,'stone');for(let i=0;i<5;i++){box('kitchen',5.47,.48,.45+i*.48,.02,.68,.45,'wood');box('kitchen',5.45,.71,.45+i*.48,.018,.018,.17,'steel');}box('kitchen',6.09,1.28,1.45,.018,.68,2.5,'tile','wall');box('kitchen',5.94,2.13,1.5,.31,.7,2.4,'cream','wall');for(let i=0;i<5;i++)box('kitchen',5.798,2.1,.48+i*.49,.016,.59,.007,'white','wall');});
  item('kitchen-north-cabinets','kitchen',()=>{box('kitchen',4.94,.46,.39,1.03,.82,.59,'oak');box('kitchen',4.93,.91,.4,1.06,.055,.63,'stone');box('kitchen',4.88,.945,.39,.58,.018,.4,'steel');box('kitchen',4.88,.951,.39,.45,.02,.29,'black');cylinder('kitchen',5.19,1.07,.26,.016,.016,.26,'steel');box('kitchen',5.08,1.19,.26,.23,.026,.025,'steel');});
  box('kitchen',5.75,.948,2.07,.48,.015,.53,'black');for(const z of [1.92,2.23]){cylinder('kitchen',5.74,.96,z,.1,.1,.018,'steel');cylinder('kitchen',5.74,1.02,z,.085,.085,.11,'black');}
  // Rebuilt base cabinets do not contain wall cabinetry. Author the wall run
  // separately, with a real recess for the reference's under-cabinet hood.
  item('kitchen-upper-cabinets','kitchen',()=>{
   const back=wallFace('east',0,-1)-.008,front=back-.30;
   box('kitchen',back-.008,1.325,1.49,.016,.75,2.42,'tile','wall');
   for(const z of [.29,2.69])box('kitchen',(front+back)/2,2.2,z,.30,.76,.018,'cream','wall');
   for(const y of [1.829,2.571])box('kitchen',(front+back)/2,y,1.49,.30,.018,2.42,'cream','wall');
   box('kitchen',back-.009,2.2,1.49,.018,.742,2.4,'cream','wall');
   for(let i=0;i<5;i++){const z=.532+i*.48;box('kitchen',front-.009,2.2,z,.018,.732,.474,'cream','wall');const knob=cylinder('kitchen',front-.024,1.91,z+(i%2?-.18:.18),.012,.012,.018,'brass','wall');knob.rotation.z=Math.PI/2;}
   for(const [a,b] of [[.29,1.67],[2.47,2.69]])box('kitchen',front+.04,1.808,(a+b)/2,.025,.008,b-a,'glow','wall');
  },false);
  item('kitchen-hood','kitchen',()=>{
   const back=wallFace('east',0,-1)-.012,center=back-.205;
   round('kitchen',center,1.776,2.07,.41,.104,.78,'black','wall');
   box('kitchen',back-.026,1.91,2.07,.042,.21,.70,'black','wall');
   // Inset twin grease filters, perimeter lip, front touch strip and task lamps.
   for(const z of [1.89,2.25]){box('kitchen',center,1.719,z,.30,.01,.326,'steel','wall');for(let i=0;i<12;i++)box('kitchen',center-.139+i*.025,1.712,z,.004,.003,.30,'black','wall');}
   box('kitchen',back-.417,1.78,2.07,.006,.046,.74,'black','wall');
   for(const z of [1.98,2.04,2.10,2.16])box('kitchen',back-.422,1.78,z,.003,.007,.012,'steel','wall');
   for(const z of [1.78,2.36])box('kitchen',back-.34,1.715,z,.036,.006,.035,'glow','wall');
  },false);
  // Bedrooms are mapped by balcony adjacency, not by an assumed photograph compass.
  bed('master',1.1,10.2,1.55,2.02,Math.PI/2,'mustard');box('master',1.25,.014,10.2,2.3,.022,2.1,'rug');
  wardrobe('master','master-wardrobe',.95,8.5425,1.6,.6,'bath-south');
  assembledItem('master-nightstand','master',.43,11.31,Math.PI/2,()=>{box('master',0,.26,0,.45,.52,.37,'wood');cylinder('master',0,.605,0,.12,.12,.17,'cream');});
  placements.push({id:'master-nightstand',backWall:'west',wallFace:wallFace('west',0,1),gap:items[items.length-1].min[0]-wallFace('west',0,1),facing:'east',rotation:Math.PI/2});
  art('master',.105,1.75,10.05,.55,.75,Math.PI/2,0);art('master',.105,1.7,10.85,.36,.48,Math.PI/2,1);
  bed('second',5.14,9.65,1.35,1.94,-Math.PI/2,'linen');box('second',5.0,.014,9.65,2.25,.022,1.85,'blue');
  wardrobe('second','second-wardrobe',5.25,7.9175,1.5,.55,'storage-south');
  item('second-nightstand','second',()=>{round('second',5.88,.31,8.66,.34,.48,.30,'wood');box('second',5.88,.39,8.504,.25,.006,.008,'brass');cylinder('second',5.88,.615,8.66,.045,.045,.13,'steel');cylinder('second',5.88,.745,8.66,.1,.12,.13,'linen');});art('second',6.095,1.7,9.5,.58,.72,-Math.PI/2,2);
  // Keep bathroom fixtures inside its original boundary; the reference dry-area relocation is unconfirmed.
  item('bath-vanity','bath',()=>{box('bath',.55,.56,7.91,.7,.48,.36,'wood');box('bath',.55,.82,7.91,.74,.06,.39,'stone');cylinder('bath',.55,.85,7.9,.18,.18,.025,'cream');round('bath',.55,1.48,8.135,.64,.78,.025,'glow','wall',Math.PI);round('bath',.55,1.48,8.115,.59,.73,.018,'mirror','wall',Math.PI);box('bath',.55,1.02,8.07,.08,.05,.07,'steel');});
  item('toilet','bath',()=>{cylinder('bath',.47,.22,6.96,.16,.13,.36,'porcelain');const bowl=mesh('bath','furniture','sphere',.47,.36,6.98,[1],'porcelain');bowl.scale.set(.21,.14,.29);const lid=mesh('bath','furniture','sphere',.47,.46,6.99,[1],'porcelain');lid.scale.set(.206,.025,.28);round('bath',.47,.61,6.73,.37,.43,.17,'porcelain');box('bath',.47,.83,6.73,.09,.009,.045,'steel');});
  // Secondary spaces keep generous circulation and unobstructed doors.
  item('study-desk','study',()=>{box('study',2.25,.75,1.63,.73,.055,1.38,'oak');for(const z of [1.05,2.21])box('study',2.25,.37,z,.58,.72,.035,'steel');});
  item('study-chair','study',()=>{round('study',2.97,.46,1.62,.45,.08,.46,'green');round('study',3.16,.7,1.62,.06,.43,.45,'linen');for(const z of [1.45,1.8])box('study',2.97,.23,z,.03,.44,.03,'steel');});
  storageRacks();laundry();
  // Trim lights are emissive surfaces, not additional shadow-casting point lights.
  for(const [room,x,z,w,d] of [['living',1.65,4.65,2.95,3.05],['dining',4.7,4.65,2.65,3.05],['master',1.6,10,2.85,3.1],['second',4.7,9.4,2.6,2.8]]){
   for(const zz of [z-d/2,z+d/2])box(room,x,2.705,zz,w,.02,.025,'glow','ceiling');
   for(const xx of [x-w/2,x+w/2])box(room,xx,2.705,z,.025,.02,d,'glow','ceiling');
  }
  details();merge();
 }
 function details(){
  // Skirting follows the common wall/opening data. Built-in furniture masks the
  // hidden lengths; it never changes structural geometry or collision walls.
  const trimRoom=(x,z)=>rooms.find(r=>!['balcony','equipment1','equipment2'].includes(r.id)&&x>r.x+.001&&x<r.x+r.w-.001&&z>r.z+.001&&z<r.z+r.d-.001);
  for(const wall of options.planLayout.walls){if(wall.guard)continue;const along=wall.a[1]===wall.b[1],length=along?wall.b[0]-wall.a[0]:wall.b[1]-wall.a[1];
    for(const side of [-1,1]){let start=null,lastRoom=null;const n=Math.ceil(length/.04);for(let i=0;i<=n;i++){const distance=i*length/n,x=wall.a[0]+(along?distance:side*(wall.t/2+.006)),z=wall.a[1]+(along?side*(wall.t/2+.006):distance),r=trimRoom(x,z),opening=(wall.openings||[]).some(o=>(o.kind!=='window'||o.scheme==='floor-to-ceiling-2025'&&!o.lining)&&distance>o.a-.025&&distance<o.b+.025),behind=blockers.some(b=>x>b.minX-.018&&x<b.maxX+.018&&z>b.minZ-.018&&z<b.maxZ+.018),valid=i<n&&r&&!opening&&!behind;
      if(start!==null&&(!valid||r!==lastRoom)){const mid=(start+distance)/2,span=distance-start;if(span>.06){const cx=wall.a[0]+(along?mid:side*(wall.t/2+.006)),cz=wall.a[1]+(along?side*(wall.t/2+.006):mid);box(lastRoom.id,cx,.036,cz,along?span:.014,.072,along?.014:span,lastRoom.id==='bath'?'stone':'oak','wall');}start=null;}
    if(valid&&start===null){start=distance;lastRoom=r;}
   }}
  }
  // Separate finish layer: visible interior aluminium profiles and timber sill.
  for(const wall of options.planLayout.walls)for(const opening of wall.openings||[]){if(opening.kind!=='window')continue;const along=wall.a[1]===wall.b[1],mid=(opening.a+opening.b)/2,span=opening.b-opening.a;
   if(opening.scheme==='floor-to-ceiling-2025'){
    // A full-height window has no sill wall or decorative cap.
    if(!opening.lining)continue;
    const side=-opening.exteriorSide,depth=opening.lining.thickness+.02,offset=side*(wall.t-opening.lining.thickness)/2;
    const x=wall.a[0]+(along?mid:offset),z=wall.a[1]+(along?offset:mid),r=trimRoom(x+side*(along?0:.1),z+side*(along?.1:0));
    if(r)box(r.id,x,opening.lining.height+.0125,z,along?span:depth,.025,along?depth:span,'oak','wall');
    continue;
   }
   for(const side of [-1,1]){const x=wall.a[0]+(along?mid:side*(wall.t/2+.018)),z=wall.a[1]+(along?side*(wall.t/2+.018):mid),r=trimRoom(x,z);if(!r)continue;
    box(r.id,x,.905,z,along?span:.065,.025,along?.065:span,r.id==='bath'?'stone':'oak','wall');
    for(const height of [.93,2.27])box(r.id,x,height,z,along?span:.025,.025,along?.025:span,'black','wall');
    for(const end of [opening.a+.015,opening.b-.015,mid])box(r.id,wall.a[0]+(along?end:side*(wall.t/2+.018)),1.6,wall.a[1]+(along?side*(wall.t/2+.018):end),along?.025:.03,1.34,along?.03:.025,'black','wall');
   }
  }
  // Small built details share existing materials and are merged with their room.
  for(const x of [.67,2.92])for(let i=0;i<15;i++)tube('living',[[x,.028,4.03+i*.13],[x+(x<1?-.035:.035),.024,4.03+i*.13]],.0015,'linen');
  item('tv-console-accessories','living',()=>{plant('living',1.87,.528,3.43,.085);book('living',2.99,.544,3.46,.18,.022,.22,'red');book('living',2.99,.576,3.46,.16,.022,.2,'blue',.08);},false);


  item('dining-accessories','dining',()=>{plant('dining',4.65,items.find(i=>i.id==='dining-table').max[1],4.67,.075);cylinder('dining',4.24,items.find(i=>i.id==='dining-table').max[1]+.085,4.9,.037,.037,.17,'steel');cylinder('dining',4.24,items.find(i=>i.id==='dining-table').max[1]+.177,4.9,.034,.034,.014,'black');
  },false);
  item('dining-sideboard-accessories','dining',()=>{round('dining',5.93,.9735,4.45,.24,.29,.22,'steel');box('dining',5.798,1.0,4.45,.014,.14,.15,'black');cylinder('dining',5.85,.86,4.64,.034,.034,.065,'cream');plant('dining',5.96,.82,4.89,.09);
  },false);
  for(const z of [.43,.91,1.39,1.87,2.35]){box('kitchen',5.448,.18,z,.012,.008,.38,'black');}
  item('kitchen-cookware','kitchen',()=>{for(const z of [1.92,2.23]){const ring=new THREE.Mesh(new THREE.TorusGeometry(.071,.008,6,32),material('steel','kitchen'));ring.rotation.x=-Math.PI/2;ring.position.set(5.74,1.08,z);layer('kitchen').add(ring);currentItem.meshes.push(ring);parts++;cylinder('kitchen',5.74,1.09,z,.019,.019,.028,'black');for(const x of [5.61,5.87])box('kitchen',x,1.025,z,.055,.022,.035,'steel');}},false);
  item('kitchen-sink-accessories','kitchen',()=>{
   const x=4.925,back=.135;cylinder('kitchen',x,.9575,back,.024,.024,.040,'stainless').name='kitchen sink mixer base';
   tube('kitchen',[[x,.9575,back],[x,1.155,back],[x,1.195,.175],[x,1.195,.36],[x,1.16,.40]],.012,'stainless').name='kitchen sink mixer spout';
   cylinder('kitchen',x,1.156,.40,.012,.012,.014,'stainless').name='kitchen sink aerator';
   box('kitchen',x+.030,1.005,back,.040,.012,.016,'stainless');
  },false);
  item('kitchen-counter-accessories','kitchen',()=>{
   round('kitchen',5.89,1.0875,.85,.21,.3,.015,'wood');cylinder('kitchen',5.69,1.0175,.95,.048,.045,.16,'cream');
  },false);
  for(const [r,x,z] of [['master',.43,11.31],['second',5.88,8.66]])item(r+'-nightstand-detail',r,()=>{book(r,x,r==='master'?.535:.565,z,.23,.022,.16,'blue',r==='master'?Math.PI/2:0);},false);
  item('bath-vanity-detail','bath',()=>{cylinder('bath',.24,.932,8.015,.027,.027,.17,'ceramic');box('bath',.24,1.021,8.015,.032,.015,.025,'black');},false);
  item('bath-shower-detail','bath',()=>{});
  item('study-accessories','study',()=>{book('study',2.24,.795,1.34,.26,.025,.2,'green');book('study',2.24,.825,1.34,.23,.025,.17,'blue');plant('study',2.2,.778,2.09,.08);},false);
  // Pleated fabric panels sit beside the glazing rather than covering a doorway.
  const curtainMaterials={},curtainMobile=options.assets.diagnostics.lod==='mobile';
  function curtainMaterial(room,sheer){
   const key=room+(sheer?'-curtain-sheer':'-curtain');if(curtainMaterials[key])return curtainMaterials[key];
   const base=material('linen',room),m=base.clone();m.onBeforeCompile=base.onBeforeCompile;m.customProgramCacheKey=base.customProgramCacheKey;m.side=THREE.DoubleSide;
   m.color.set(sheer?'#f2efe7':room==='living'?'#d5d0c4':'#b4aa99').convertSRGBToLinear();m.roughness=.96;m.metalness=0;m.normalScale.set(.018,.018);m.userData={...base.userData,envStrength:.018,houseReflectionStrength:.12};
   // Fine weave carries no large baked creases; drape comes from the shell.
   const weave=surfaceTexture('fabric');m.map=weave.map;m.normalMap=null;m.roughnessMap=null;m.bumpMap=weave.bump;m.bumpScale=.00012;
   if(sheer){m.transparent=true;m.opacity=.38;m.depthWrite=false;}
   curtainMaterials[key]=m;materials[key]=m;return m;
  }
  function curtain(room,cx,cz,w,angle,sheer=false){
   const h=2.69,nx=curtainMobile?32:64,ny=curtainMobile?10:18,folds=sheer?7:4,amplitude=sheer?.018:.043,thickness=sheer?.0008:.0024,positions=[],uv=[],indices=[];
   // Closed woven shell: smooth full-height wave pleats, softer near the hem.
   for(let side=0;side<2;side++)for(let j=0;j<=ny;j++)for(let i=0;i<=nx;i++){
    const u=i/nx,v=j/ny,phase=u*Math.PI*2*folds+.12*Math.sin(v*2.2+u*3),z=amplitude*(.9+.1*(1-v))*Math.cos(phase)+.006*(1-v)*Math.sin(u*7);
    positions.push((u-.5)*w,(v-.5)*h-.006*(1-v)*Math.sin(u*Math.PI*folds)**2,z+(side?-.5:.5)*thickness);uv.push(u*w,v*h);
   }
   const stride=nx+1,face=(nx+1)*(ny+1);
   for(let j=0;j<ny;j++)for(let i=0;i<nx;i++){const a=j*stride+i,b=a+1,c=a+stride,d=c+1;indices.push(a,b,c,b,d,c,a+face,c+face,b+face,b+face,c+face,d+face);}
   const edge=[];for(let i=0;i<nx;i++)edge.push(i);for(let j=0;j<ny;j++)edge.push(j*stride+nx);for(let i=nx;i>0;i--)edge.push(ny*stride+i);for(let j=ny;j>0;j--)edge.push(j*stride);
   for(let k=0;k<edge.length;k++){const a=edge[k],b=edge[(k+1)%edge.length];indices.push(a,b+face,b,a,a+face,b+face);}
   const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(positions,3));g.setAttribute('uv',new THREE.Float32BufferAttribute(uv,2));g.setIndex(indices);g.computeVertexNormals();
   const m=new THREE.Mesh(g,curtainMaterial(room,sheer));m.position.set(cx,.031+h/2,cz);m.rotation.y=angle;m.castShadow=!sheer;m.receiveShadow=true;layer(room,'wall').add(m);parts++;
  }
  const curtainRuns=[{room:'living',axis:'z',fixed:.255,start:3.5,end:5.87,angle:Math.PI/2},{room:'master',axis:'x',fixed:11.57,start:.64,end:2.46,angle:0},{room:'second',axis:'x',fixed:10.79,start:3.64,end:5.66,angle:0}];
  for(const r of curtainRuns){
   const along=r.axis==='x',width=.38,mid=(r.start+r.end)/2,span=r.end-r.start+width;
   for(const s of [r.start,r.end]){curtain(r.room,along?s:r.fixed,along?r.fixed:s,width,r.angle);const inset=along?(s<mid?.12:-.12):(s<mid?.12:-.12);curtain(r.room,along?s+inset:r.fixed-.07,along?r.fixed+.07:s+inset,.27,r.angle,true);}
   box(r.room,along?mid:r.fixed,2.751,along?r.fixed:mid,along?span:.115,.058,along?.115:span,'cream','wall');
   box(r.room,along?mid:r.fixed,2.718,along?r.fixed:mid,along?span-.018:.025,.008,along?.025:span-.018,'black','wall');
  }
 }
 function merge() {
  // Merge by material within each visibility layer to keep mobile draw calls bounded.
  for(const parent of Object.values(layers)){
   const buckets=new Map();parent.updateMatrixWorld(true);const inverse=parent.matrixWorld.clone().invert();const meshes=[];parent.traverse(m=>{if(m.isMesh)meshes.push(m);});
   for(const m of meshes){const key=m.material.uuid;if(!buckets.has(key))buckets.set(key,{material:m.material,positions:[],normals:[],uvs:[],colors:[],parts:[]});const b=buckets.get(key),g=m.geometry.index?m.geometry.toNonIndexed():m.geometry.clone(),start=b.positions.length/3;for(const p of m.userData.houseParts||[{name:m.name||parent.name+' / '+m.material.userData.houseMaterial,start:0,count:g.attributes.position.count}])b.parts.push({...p,start:p.start+start});g.applyMatrix4(inverse.clone().multiply(m.matrixWorld));for(const [name,attribute] of [['positions','position'],['normals','normal'],['uvs','uv']])for(const value of g.attributes[attribute].array)b[name].push(value);if(g.attributes.color)for(const value of g.attributes.color.array)b.colors.push(value);else for(let c=0;c<g.attributes.position.count*3;c++)b.colors.push(1);g.dispose();}
   parent.clear();for(const b of buckets.values()){const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(b.positions,3));g.setAttribute('normal',new THREE.Float32BufferAttribute(b.normals,3));g.setAttribute('uv',new THREE.Float32BufferAttribute(b.uvs,2));g.setAttribute('color',new THREE.Float32BufferAttribute(b.colors,3));g.userData.houseParts=b.parts;b.material.vertexColors=true;g.computeBoundingSphere();const m=new THREE.Mesh(g,b.material);m.name=parent.name+' / '+b.material.userData.houseMaterial;m.castShadow=!b.material.transparent&&b.material.emissiveIntensity<1;m.receiveShadow=true;parent.add(m);}
  }
 }
 function update(nextMode=mode) {
  updateTelevision();
  mode=nextMode;$('showFurniture').disabled=preset==='bare';if(preset==='bare')$('showFurniture').checked=false;const visible=$('showFurniture').checked;group.visible=preset==='a'&&visible;
  for(const g of Object.values(layers))g.visible=g.userData.layer==='ceiling'?mode==='walk'&&$('showCeiling').checked:g.userData.layer==='wall'?mode==='walk':true;
  const on=$('showLights').checked;for(const m of glowing)m.emissiveIntensity=on?.65*(options.fixtureGain??.5)*Number($('lightPower').value):0;
  const daylight=document.body.dataset.time!=='night',reflectionPower=daylight?.85:on?.28:.02;for(const m of Object.values(materials))m.envMapIntensity=m.userData.envStrength*reflectionPower;
  $('decorPreset').value=preset;$('decorStatus').textContent=preset==='a'?'家装预设 A · 暖木 / 米白 / 深蓝。床头与衣柜靠墙，电视在北侧，沙发在南侧。':'毛坯方案 · 无家具，墙面、天花板与地面为水泥基底，可继续调整颜色和材质。';renderer.shadowMap.needsUpdate=true;
 }
 function presetPalette(value){const data={};for(const room of rooms){data[room.id]=clone(value==='bare'?barePalette:palette);if(value==='a'&&['kitchen','bath','storage','balcony','equipment1','equipment2'].includes(room.id)){data[room.id].floor={material:'tile',color:room.id==='bath'?'#c3beb2':'#c8c1b2'};if(room.id==='bath')data[room.id].wall={material:'tile',color:'#c4beb0'};}}return data;}
 function apply(value,restoring=false) {
  if(!['bare','a'].includes(value))value='bare';
  if(!restoring&&value!==preset){
   if(value==='a'){bareFinishes=clone(finishes.diagnostics.rooms);finishes.restore(aFinishes||presetPalette('a'));$('showFurniture').checked=true;}
   else {aFinishes=clone(finishes.diagnostics.rooms);finishes.restore(bareFinishes||presetPalette('bare'));}
  }
  preset=value;if(preset==='a')build();update();
 }
 finishes.restore(presetPalette('bare'));
 $('decorPreset').addEventListener('change',e=>apply(e.target.value));
 return {apply,update,itemsForDoor,restore(data){bareFinishes=data?.bareFinishes&&typeof data.bareFinishes==='object'?clone(data.bareFinishes):null;aFinishes=data?.aFinishes&&typeof data.aFinishes==='object'?clone(data.aFinishes):null;apply(data?.preset||'bare',true);if(preset==='bare')finishes.restore(bareFinishes||presetPalette('bare'));},read(){return {preset,bareFinishes:preset==='bare'?clone(finishes.diagnostics.rooms):bareFinishes?clone(bareFinishes):null,aFinishes:preset==='a'?clone(finishes.diagnostics.rooms):aFinishes?clone(aFinishes):null};},clearAt(x,z){if(preset!=='a'||!$('showFurniture').checked)return true;const px=x+3.1,pz=z+6.25,r=.13;return !blockers.some(b=>px>b.minX-r&&px<b.maxX+r&&pz>b.minZ-r&&pz<b.maxZ+r);},get diagnostics(){return {preset,built,visible:group.visible,parts,doubleSidedMaterials:Object.keys(materials).filter(k=>materials[k].side===THREE.DoubleSide),mergedMeshes:Object.values(layers).reduce((n,g)=>n+g.children.length,0),items:clone(items),placements:clone(placements),mounting:clone(mounting),blockingObjects:blockers.length,furnitureCount:preset==='bare'?0:items.length,architectureUnchanged:true,lighting:'Architectural bake; shadowed sunlight, room-captured PMREM reflections, depth contact occlusion, linear PBR materials'};}};
}

/* B/C furniture layouts use the same authored metric assets as 89A. */
function createApartmentDecor(options){
 const {root,renderer,rooms,finishes,apartment,assets}=options,$=id=>document.getElementById(id),[ox,oz]=apartment.offset;
 const group=new THREE.Group();group.name='家装预设 A';root.add(group);
 const layers={},materials={},items=[],mounting=[];let built=false,preset='bare',mode='orbit',bareFinishes=null,aFinishes=null,parts=0;
 const palette={wood:'#96704e',oak:'#bc936b',cream:'#eee6d8',white:'#f4f0e7',navy:'#2e3c4b',blue:'#45576d',linen:'#c3b8a6',mustard:'#b3a05e',rug:'#c6bfb1',black:'#252b2d',steel:'#a4aaa7',orange:'#b95d30',green:'#617260',tile:'#c5bfb2',stone:'#ddd5c4',glow:'#fff0d0',mirror:'#839ba0',red:'#944e39',chrome:'#b9bdbb',seam:'#596975',ceramic:'#dcd4bf',brass:'#8d7652',leaf:'#546b47',soil:'#403b32',applianceIvory:'#eeeade',porcelain:'#f2f0e9',applianceWhite:'#f1f0e9',graphite:'#24282b',smokeGlass:'#19282d',showerGlass:'#c5d7d4',stainless:'#b7bfba',silicone:'#c9c2b8'};
 function material(name,room){const key=room+'-'+name;if(materials[key])return materials[key];const fabric=['navy','blue','linen','mustard','rug'].includes(name),metal=['steel','brass','chrome','stainless'].includes(name),wood=['wood','oak'].includes(name),texture=wood?'wood':fabric?(name==='navy'?'fabric':'fabric_plain'):name==='stone'?'stone':null;
  const m=new THREE.MeshStandardMaterial({color:new THREE.Color(palette[name]||palette.cream).convertSRGBToLinear(),roughness:fabric?.93:wood?.46:name==='porcelain'?.24:metal?.32:.68,metalness:metal?.82:0});
  if(texture){const t=assets.maps(texture);m.map=t.color;m.normalMap=fabric?null:t.normal;m.normalScale.set(.12,.12);m.roughnessMap=t.roughness;}
  if(name==='applianceIvory')m.roughness=.78;
  if(name==='showerGlass'){m.transparent=true;m.opacity=.13;m.depthWrite=false;m.roughness=.08;}
  m.userData.houseMaterial=name;m.userData.houseReflectionStrength=fabric?.03:metal?.7:name==='porcelain'?.3:.16;options.shade(m,room);materials[key]=m;return m;
 }
 function layer(room,kind='furniture'){const key=room+'-'+kind;if(!layers[key]){const g=new THREE.Group();g.name=key;g.userData.layer=kind;group.add(g);layers[key]=g;}return layers[key];}
 function bounds(node){root.updateMatrixWorld(true);return new THREE.Box3().setFromObject(node).applyMatrix4(root.matrixWorld.clone().invert());}
 function add(id,room,model,rect,angle=0,height=null,y=.0015,blocking=true){
  const g=new THREE.Group();g.name=id;layer(room).add(g);const meshes=assets.add(model,g,n=>material(n,room));if(!meshes)throw Error('Missing furniture '+model);const inner=meshes[0].parent;
  if(model==='shower'){
   // The north side contains the real bathroom window. Mount the fixture set
   // on the west solid wall, while retaining the south-facing glass entrance.
   const fixtureNames=new Set(['shower pipe wall rosette','rain shower riser','overhead rain shower','rain head silicone nozzle','thermostatic mixer body','mixer end control','hand shower hose','hand shower handle','hand shower head','hand shower wall clip','wall soap shelf','shelf mounting bracket','shower bottle','bottle pump']);
   const matrix=new THREE.Matrix4().makeScale(.78/rect[2],1,.819/rect[3]).multiply(new THREE.Matrix4().makeRotationY(Math.PI/2));matrix.setPosition(-.39+.4*.78/rect[2],0,.08);
   const normal=new THREE.Matrix3().getNormalMatrix(matrix);
   for(const mesh of meshes){mesh.geometry=mesh.geometry.clone();const geometry=mesh.geometry,vertices=new Set(),enclosure=new Set(),omit=new Set();for(const part of mesh.userData.houseParts||[]){const name=part.name.split(' / ').pop().replace(/\.\d+$/,'');for(let i=part.start;i<part.start+part.count;i++){const index=geometry.index?geometry.index.getX(i):i;if(fixtureNames.has(name))vertices.add(index);else if(apartment.id==='b')enclosure.add(index);if(apartment.id==='c'&&name==='8 mm fixed side glass')omit.add(i);}}
    // B occupies the north-west corner: the east side needs glass, while the
    // west wall carries the fixture. Mirror the enclosure without mirroring
    // its independently fitted plumbing. C spans between two solid side walls.
    if(enclosure.size){for(const i of enclosure){geometry.attributes.position.setX(i,-geometry.attributes.position.getX(i));geometry.attributes.normal.setX(i,-geometry.attributes.normal.getX(i));}const indices=geometry.index.array;for(let i=0;i<indices.length;i+=3)if(enclosure.has(indices[i])&&enclosure.has(indices[i+1])&&enclosure.has(indices[i+2]))[indices[i+1],indices[i+2]]=[indices[i+2],indices[i+1]];}
    for(const i of vertices){const p=new THREE.Vector3().fromBufferAttribute(geometry.attributes.position,i).applyMatrix4(matrix),n=new THREE.Vector3().fromBufferAttribute(geometry.attributes.normal,i).applyMatrix3(normal).normalize();geometry.attributes.position.setXYZ(i,p.x,p.y,p.z);geometry.attributes.normal.setXYZ(i,n.x,n.y,n.z);}if(omit.size){let start=0;mesh.userData.houseParts=(mesh.userData.houseParts||[]).map(part=>{let count=0;for(let i=part.start;i<part.start+part.count;i++)if(!omit.has(i))count++;const value={...part,start,count};start+=count;return value;}).filter(p=>p.count);geometry.setIndex(Array.from(geometry.index.array).filter((_,i)=>!omit.has(i)));}geometry.attributes.position.needsUpdate=geometry.attributes.normal.needsUpdate=true;geometry.computeBoundingBox();geometry.computeBoundingSphere();}
  }
  inner.rotation.y=angle;root.updateMatrixWorld(true);
  const box=new THREE.Box3().setFromObject(g).applyMatrix4(root.matrixWorld.clone().invert()),size=box.getSize(new THREE.Vector3()),center=box.getCenter(new THREE.Vector3());
  // Centre the rotated bounds, so asymmetric backs/handles cannot shift the
  // authored mounting rectangle after a 90-degree turn.
  inner.position.set(-center.x,-box.min.y,-center.z);g.scale.set(rect[2]/size.x,height?height/size.y:1,rect[3]/size.z);g.position.set(rect[0]+rect[2]/2+ox,y,rect[1]+rect[3]/2+oz);root.updateMatrixWorld(true);
  const b=bounds(g),item={id,room,min:b.min.toArray(),max:b.max.toArray(),blocking};
  if(model==='balcony-vanity'){
   // B/C balcony sides are low guards, so tall storage and the mirror must
   // belong to a floor-standing cabinet, not hang from an absent upper wall.
   const support=new THREE.Group();support.name='floor-standing vanity rear frame';g.add(support);
   const backAxis=Math.abs(Math.sin(angle))>.5?'x':'z',across=backAxis==='x'?'z':'x',side=Math.sign(backAxis==='x'?Math.sin(angle):Math.cos(angle)),depth=.024/g.scale[backAxis],width=.024/g.scale[across],back=side*(size[backAxis]/2-depth/2-.002/g.scale[backAxis]);
   const piece=(x,y,z,w,h,d)=>{const m=new THREE.Mesh(new THREE.BoxGeometry(w,h,d),material('oak',room));m.position.set(x,y,z);m.name='vanity structural rear frame';m.castShadow=m.receiveShadow=true;support.add(m);};
   const frame=(u,y,w,h)=>backAxis==='x'?piece(back,y,u,depth,h,w):piece(u,y,back,w,h,depth);
   const top=2.222,bottom=.118;for(const u of [-size[across]/2+width/2,size[across]/2-width/2])frame(u,(top+bottom)/2,width,top-bottom);
   for(const y of [.137,.75,1.84,2.208])frame(0,y,size[across]-width*2,.028);
   item.support='floor-standing cabinet rear frame';
  }
  if(apartment.id==='c'&&model==='chair')item.frontDirection=[-Math.sin(angle),0,-Math.cos(angle)];
  if(model==='shower'){
   const mounts=new THREE.Box3(),inverse=root.matrixWorld.clone().invert();for(const mesh of meshes)for(const part of mesh.userData.houseParts||[])if(part.name.split(' / ').pop().replace(/\.\d+$/,'')==='shower pipe wall rosette'){const geometry=mesh.geometry,matrix=inverse.clone().multiply(mesh.matrixWorld);for(let i=part.start;i<part.start+part.count;i++){const index=geometry.index?geometry.index.getX(i):i;mounts.expandByPoint(new THREE.Vector3().fromBufferAttribute(geometry.attributes.position,index).applyMatrix4(matrix));}}
   item.fixtureMounts={min:mounts.min.toArray(),max:mounts.max.toArray()};
  }
  if(apartment.id==='c'&&['sofa','toilet'].includes(model)){
   item.frontDirection=model==='sofa'?[-Math.sin(angle),0,-Math.cos(angle)]:[Math.sin(angle),0,Math.cos(angle)];
   const back=new THREE.Box3(),inverse=root.matrixWorld.clone().invert();
   for(const mesh of meshes)for(const part of mesh.userData.houseParts||[])if(model==='sofa'?part.name.endsWith(' / compressed back cushion'):part.name.endsWith(' / one piece cistern')){const geometry=mesh.geometry,matrix=inverse.clone().multiply(mesh.matrixWorld);for(let i=part.start;i<part.start+part.count;i++){const index=geometry.index?geometry.index.getX(i):i;back.expandByPoint(new THREE.Vector3().fromBufferAttribute(geometry.attributes.position,index).applyMatrix4(matrix));}}
   item.backSurface={min:back.min.toArray(),max:back.max.toArray()};
  }
  if(model==='master-bed'||model==='second-bed'){
   // Record the actual upholstered headboard vertices, rather than assuming
   // the whole bed's bounding edge is its head. Retain this before merging.
   const head=new THREE.Box3(),inverse=root.matrixWorld.clone().invert();
   for(const mesh of meshes)for(const part of mesh.userData.houseParts||[])if(part.name.endsWith(' / upholstered headboard')){const geometry=mesh.geometry,matrix=inverse.clone().multiply(mesh.matrixWorld);for(let i=part.start;i<part.start+part.count;i++){const index=geometry.index?geometry.index.getX(i):i;head.expandByPoint(new THREE.Vector3().fromBufferAttribute(geometry.attributes.position,index).applyMatrix4(matrix));}}
   item.headboard={min:head.min.toArray(),max:head.max.toArray(),direction:[-Math.sin(angle),0,-Math.cos(angle)]};
  }
  items.push(item);parts+=meshes.length;return g;
 }
 function box(id,room,rect,y,h,name='wood',kind='furniture',blocking=false){const m=new THREE.Mesh(new THREE.BoxGeometry(rect[2],h,rect[3]),material(name,room));m.name=id;m.position.set(ox+rect[0]+rect[2]/2,y+h/2,oz+rect[1]+rect[3]/2);m.castShadow=m.receiveShadow=true;layer(room,kind).add(m);parts++;if(blocking){const b=bounds(m);items.push({id,room,min:b.min.toArray(),max:b.max.toArray(),blocking});}return m;}
 function tv(room,x,z,w,angle,y=.77){const g=new THREE.Group();g.name='table supported television';layer(room,'wall').add(g);g.position.set(x+ox,y,z+oz);g.rotation.y=angle;const body=new THREE.Mesh(new THREE.BoxGeometry(w,.7,.045),material('black',room));body.position.y=.35;g.add(body);const screen=new THREE.Mesh(new THREE.BoxGeometry(w-.035,.665,.002),material('smokeGlass',room));screen.position.set(0,.35,.0235);g.add(screen);
  const top=items.find(i=>i.id==='tv-console').max[1]-y;
  for(const [name,cy,width,height,depth] of [['television pedestal foot',top+.009,.40,.018,.18],['television pedestal stem',(top+.018+.05)/2,.06,.05-top-.018,.035]]){const m=new THREE.Mesh(new THREE.BoxGeometry(width,height,depth),material('black',room));m.name=name;m.position.set(0,cy,name.endsWith('foot')?.07:0);m.castShadow=m.receiveShadow=true;g.add(m);}parts+=4;}
 function shelves(room,x,z,w,d){for(let i=0;i<6;i++)box('rack-shelf-'+i,room,[x,z,w,d],.20+i*.43,.018,'oak');for(const a of [x,x+w-.024])for(const b of [z,z+d-.024])box('rack-post',room,[a,b,.024,.024],.0015,2.43,'steel');}
 function faucet(x,z,angle){
  const g=new THREE.Group();g.name='kitchen mixer';g.position.set(x+ox,0,z+oz);g.rotation.y=angle;layer('kitchen').add(g);
  const put=(geometry,p)=>{const m=new THREE.Mesh(geometry,material('stainless','kitchen'));m.position.set(...p);m.castShadow=m.receiveShadow=true;g.add(m);parts++;return m;};
  put(new THREE.CylinderGeometry(.024,.024,.04,24),[0,.958,0]);
  const curve=new THREE.CatmullRomCurve3([[0,.958,0],[0,1.145,0],[0,1.195,.04],[0,1.195,.22],[0,1.16,.265]].map(p=>new THREE.Vector3(...p))),geometry=closeHouseTubeGeometry(new THREE.TubeGeometry(curve,40,.012,12,false));put(geometry,[0,0,0]);
  put(new THREE.CylinderGeometry(.012,.012,.014,24),[0,1.154,.265]);put(new THREE.BoxGeometry(.04,.012,.016),[.03,1.005,0]);
 }
 function hood(x,z,angle){
  const g=new THREE.Group();g.name='wall mounted extractor hood';g.position.set(x+ox,0,z+oz);g.rotation.y=angle;layer('kitchen','wall').add(g);
  const put=(p,size,name)=>{const m=new THREE.Mesh(new THREE.BoxGeometry(...size),material(name,'kitchen'));m.position.set(...p);m.castShadow=m.receiveShadow=true;g.add(m);parts++;};
  put([0,1.69,.205],[.70,.11,.41],'graphite');put([0,1.754,.205],[.70,.018,.41],'steel');put([0,2.12,.09],[.28,.70,.18],'steel');
  put([0,1.675,.414],[.66,.052,.008],'smokeGlass');put([.23,1.68,.419],[.07,.009,.002],'cream');
  for(const a of [-.17,.17]){put([a,1.63,.205],[.28,.008,.29],'stainless');for(let i=0;i<7;i++)put([a-.108+i*.036,1.624,.205],[.005,.004,.24],'graphite');}
 }
 function hob(x,z,angle){
  const g=new THREE.Group();g.name='kitchen two burner hob';g.position.set(x+ox,0,z+oz);g.rotation.y=angle;layer('kitchen').add(g);
  const put=(geometry,p,name)=>{const m=new THREE.Mesh(geometry,material(name,'kitchen'));m.position.set(...p);m.castShadow=m.receiveShadow=true;g.add(m);parts++;return m;};
  put(new THREE.BoxGeometry(.70,.018,.40),[0,.948,.205],'graphite');
  for(const cx of [-.18,.18]){const ring=put(new THREE.TorusGeometry(.071,.007,8,40),[cx,.973,.205],'steel');ring.rotation.x=-Math.PI/2;put(new THREE.CylinderGeometry(.04,.04,.012,32),[cx,.966,.205],'black');for(const dz of [-.08,.08])put(new THREE.BoxGeometry(.13,.018,.015),[cx,.965,.205+dz],'steel');}
  for(const cx of [-.055,.055])put(new THREE.CylinderGeometry(.014,.014,.018,24),[cx,.967,.365],'black');
 }
 function curtains(room,x,z,span,angle=0){
  const parent=new THREE.Group();parent.position.set(x+ox,0,z+oz);parent.rotation.y=angle;layer(room,'wall').add(parent);
  for(const side of [-1,1]){const nx=32,ny=8,w=.32,h=2.66,t=.002,p=[],uv=[],indices=[],stride=nx+1,face=stride*(ny+1);
   for(let s=0;s<2;s++)for(let j=0;j<=ny;j++)for(let i=0;i<=nx;i++){const u=i/nx,v=j/ny;p.push(side*(span/2-.08)+(u-.5)*w,.035+v*h,.035*Math.cos(u*Math.PI*8)+(s?-.5:.5)*t);uv.push(u*w,v*h);}
   for(let j=0;j<ny;j++)for(let i=0;i<nx;i++){const a=j*stride+i,b=a+1,c=a+stride,d=c+1;indices.push(a,b,c,b,d,c,a+face,c+face,b+face,b+face,c+face,d+face);}
   const edge=[];for(let i=0;i<nx;i++)edge.push(i);for(let j=0;j<ny;j++)edge.push(j*stride+nx);for(let i=nx;i>0;i--)edge.push(ny*stride+i);for(let j=ny;j>0;j--)edge.push(j*stride);
   for(let i=0;i<edge.length;i++){const a=edge[i],b=edge[(i+1)%edge.length];indices.push(a,b+face,b,a,a+face,b+face);}
   const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(p,3));g.setAttribute('uv',new THREE.Float32BufferAttribute(uv,2));g.setIndex(indices);g.computeVertexNormals();const m=new THREE.Mesh(g,material('linen',room));m.castShadow=m.receiveShadow=true;parent.add(m);parts++;
  }
 }
 function bench(room,x,z,w,d,back='north'){
  box('dining-bench-base',room,[x,z,w,d],.0015,.39,'oak','furniture',true);
  box('dining-bench-seat',room,[x,z,w,d],.3915,.07,'linen');
  box('dining-bench-back',room,back==='west'?[x,z,.055,d]:[x,z,w,.055],.4615,.37,'linen');
 }
 function compactSecondWardrobe(){
  // The short west-wall cabinet has full hanging depth. Its doors face the
  // open north aisle instead of opening into the side of the bed.
  const x=ox+3.285,z=oz+5.785,w=.76,d=.58,h=2.40;
  const parent=new THREE.Group();parent.name='second-wardrobe';layer('second').add(parent);
  const put=(name,c,size,finish='cream',node=parent)=>{const m=new THREE.Mesh(new THREE.BoxGeometry(...size),material(finish,'second'));m.name=name;m.position.set(...c);m.castShadow=m.receiveShadow=true;node.add(m);parts++;return m;};
  put('wardrobe recessed plinth',[x+.265,.065,z+w/2],[.49,.13,w-.04],'black');
  put('wardrobe wall backing',[x+.006,h/2,z+w/2],[.012,h,w-.036]);
  for(const a of [z+.009,z+w-.009])put('wardrobe end panel',[x+.274,h/2,a],[.548,h,.018]);
  // Recessed fixed stiles close the hinge-side reveals. They terminate before
  // the shelves and stay behind the moving leaf/hardware envelope.
  for(const a of [z+.0315,z+w-.0315])put('wardrobe recessed face stile',[x+.527,1.265,a],[.018,2.23,.027]);
  for(const y of [.14,h-.009])put('wardrobe horizontal panel',[x+.280,y,z+w/2],[.536,.018,w-.036]);
  put('wardrobe upper shelf',[x+.280,1.94,z+w/2],[.536,.018,w-.090],'oak');
  put('wardrobe hanging rail',[x+.290,1.82,z+w/2],[.018,.018,w-.05],'brass');
  const leaves=[];
  for(let i=0;i<2;i++){
   const a=z+.045+i*(w-.090)/2,b=z+.045+(i+1)*(w-.090)/2-.003;
   const leaf=new THREE.Group();leaf.name='wardrobe hinged leaf '+i;parent.add(leaf);
   put('wardrobe panel door',[x+.558,1.265,(a+b)/2],[.018,2.23,b-a],'cream',leaf);
   const handleZ=i===0?b-.032:a+.032;
   put('wardrobe brass handle',[x+.574,1.16,handleZ],[.012,.28,.008],'brass',leaf);
   for(const y of [1.05,1.27])put('wardrobe handle foot',[x+.568,y,handleZ],[.012,.018,.008],'brass',leaf);
   const hingeZ=i===0?a:b;
   for(const y of [.42,1.22,2.13]){const pin=new THREE.Mesh(new THREE.CylinderGeometry(.004,.004,.05,12),material('chrome','second'));pin.name='wardrobe hinge pin';pin.position.set(x+.549,y,hingeZ);pin.castShadow=pin.receiveShadow=true;leaf.add(pin);parts++;}
   const bnd=bounds(leaf);leaves.push({min:bnd.min.toArray(),max:bnd.max.toArray(),pivot:[x+.549,hingeZ],angle:i===0?Math.PI/2:-Math.PI/2});
  }
  const b=bounds(parent);items.push({id:'second-wardrobe',room:'second',min:b.min.toArray(),max:b.max.toArray(),blocking:true,frontDirection:[1,0,0],backWall:'c-wall-12',cabinetDoors:leaves,storage:{width:w,depth:d,height:h,clearInternalDepth:.518},useZone:{min:[x+.965,0,z],max:[x+1.615,2.4,z+w]}});
 }
 function build(){if(built)return;built=true;
  if(apartment.id==='b'){
   add('living-sofa','living','sofa',[.085,4.65,.847,2.10],-Math.PI/2);add('coffee-table','living','coffee',[1.35,5.35,.60,.55]);add('tv-console','living','console',[3.068,5.20,.347,1.40],-Math.PI/2);tv('living',3.24,5.90,1.26,-Math.PI/2);
   // Keep the hall's full axis open. A two-seat breakfast booth against the
   // kitchen's south wall also leaves the cross-route to the bedrooms open;
   // loose chairs here would occupy that turn even with a clear east aisle.
   bench('dining',1.55,2.535,1.10,.42);add('dining-table','dining','dining-table',[1.55,3.02,1.10,.65],Math.PI/2,.75);
   add('fridge','dining','fridge',[2.708,2.535,.707,.62],Math.PI);
   add('kitchen-sink','kitchen','kitchen-north',[1.585,.085,1.16,.665]);add('kitchen-cook','kitchen','kitchen-east',[2.745,.75,.67,1.615],-Math.PI/2,null,.0015);faucet(2.165,.1525,0);hood(3.415,1.95,-Math.PI/2);
   add('study-desk','study','study-desk',[7.285,1.80,.73,1.38],-Math.PI/2);add('study-chair','study','chair',[6.62,2.20,.563,.436],-Math.PI/2);
   add('bath-shower','bath','shower',[3.585,1.585,.78,.819]);add('toilet','bath','toilet',[4.65,1.585,.394,.736]);add('bath-vanity','bath','vanity',[3.585,2.975,.8,.44],0,null,.31,false);
   add('master-bed','master','master-bed',[7.495,6.45,2.02,1.50],-Math.PI/2);add('master-wardrobe','master','master-wardrobe',[8.935,4.885,.58,1.40],-Math.PI/2);box('master-nightstand','master',[9.115,8.05,.40,.40],.0015,.48,'oak','furniture',true);
   add('second-bed','second','second-bed',[3.585,6.05,1.94,1.20],Math.PI/2);add('second-wardrobe','second','second-wardrobe',[3.585,4.885,1.50,.58]);box('second-nightstand','second',[3.585,7.35,.40,.40],.0015,.48,'oak','furniture',true);
   add('balcony-laundry','balcony','laundry-stack',[.085,7.78,.696,.68],-Math.PI/2);add('balcony-vanity','balcony','balcony-vanity',[.085,7.27,.567,.5],-Math.PI/2);
   box('corner-base','kitchen',[2.745,.085,.67,.665],.0015,.9,'oak');box('corner-top','kitchen',[2.745,.085,.67,.665],.9015,.038,'stone');
   shelves('storage',9.285,3.585,.23,1.13);shelves('storage',8.45,3.585,.835,.23);shelves('storage',8.60,4.485,.685,.23);
   curtains('second',4.95,7.67,1.75);curtains('master',8.0,8.37,2.0);
  }else{
   // The model's back is +Z: angle zero puts its back against the bedroom
   // wall and its seats towards the north-wall TV. Keep the east hall open.
   add('living-sofa','living','sofa',[3.285,4.768,1.65,.847],0);
   add('tv-console','living','console',[3.05,2.685,1.45,.32]);tv('living',3.775,2.735,1.20,0,.77);
   add('dining-table','dining','dining-table',[1.585,2.785,.55,1.05],Math.PI/2,.75);
   add('dining-chair-1','dining','chair',[2.185,2.82,.40,.40],Math.PI/2,.74);
   add('dining-chair-2','dining','chair',[2.185,3.40,.40,.40],Math.PI/2,.74);
   add('kitchen-sink','kitchen','kitchen-north',[2.685,.75,.665,1.12],Math.PI/2);add('kitchen-cook','kitchen','kitchen-east',[3.35,.085,1.165,.665]);faucet(2.7525,1.31,Math.PI/2);hood(3.93,.085,0);add('fridge','kitchen','fridge',[2.685,1.87,.707,.62],-Math.PI/2);
   add('bath-shower','bath','shower',[.085,2.685,1.33,.90]);
   add('toilet','bath','toilet',[.085,3.87,.736,.394],Math.PI/2);
   add('bath-vanity','bath','vanity',[.085,4.50,.44,.65],-Math.PI/2,null,.31,false);
   add('master-bed','master','master-bed',[.085,6.95,2.02,1.50],Math.PI/2);add('master-wardrobe','master','master-wardrobe',[.085,5.785,1.6,.58]);box('master-nightstand','master',[.085,8.54,.40,.35],.0015,.48,'oak','furniture',true);
   add('second-bed','second','second-bed',[3.285,6.565,1.94,1.20],Math.PI/2);
   compactSecondWardrobe();
   add('balcony-laundry','balcony','laundry-stack',[5.319,9.10,.696,.68],Math.PI/2);add('balcony-vanity','balcony','balcony-vanity',[5.448,8.59,.567,.5],Math.PI/2);
   box('corner-base','kitchen',[2.685,.085,.665,.665],.0015,.9,'oak');box('corner-top','kitchen',[2.685,.085,.665,.665],.9015,.038,'stone');
   curtains('master',1.6,8.97,1.95);curtains('second',4.65,8.17,1.9);
  }
  if(apartment.id==='b')hob(3.415,1.95,-Math.PI/2);else hob(3.93,.085,0);
  // Unit-size and mounting diagnostics are recorded before material merging.
  for(const item of items){const r=rooms.find(r=>r.id===item.room),gaps=[item.min[0]-r.x,r.x+r.w-item.max[0],item.min[2]-r.z,r.z+r.d-item.max[2]];mounting.push({id:item.id,room:item.room,roomBoundaryGaps:gaps});}
  for(const parent of Object.values(layers)){parent.updateMatrixWorld(true);const inv=parent.matrixWorld.clone().invert(),buckets=new Map(),meshes=[];parent.traverse(m=>{if(m.isMesh)meshes.push(m)});
   for(const m of meshes){if(!buckets.has(m.material))buckets.set(m.material,{position:[],normal:[],uv:[],color:[]});const b=buckets.get(m.material),g=m.geometry.index?m.geometry.toNonIndexed():m.geometry.clone();g.applyMatrix4(inv.clone().multiply(m.matrixWorld));for(const key of ['position','normal','uv'])for(const v of g.attributes[key].array)b[key].push(v);if(g.attributes.color){for(const v of g.attributes.color.array)b.color.push(v);}else for(let i=0;i<g.attributes.position.count*3;i++)b.color.push(1);g.dispose();}
   parent.clear();for(const [mat,b] of buckets){const g=new THREE.BufferGeometry();for(const key of ['position','normal','uv','color'])g.setAttribute(key,new THREE.Float32BufferAttribute(b[key],key==='uv'?2:3));mat.vertexColors=true;const m=new THREE.Mesh(g,mat);m.castShadow=!mat.transparent;m.receiveShadow=true;parent.add(m);}
  }
 }
 function presetPalette(value){return Object.fromEntries(rooms.map(r=>[r.id,value==='bare'?{wall:{color:'#b8b6ae',material:'concrete'},ceiling:{color:'#c5c2b9',material:'concrete'},floor:{color:'#a29f96',material:'concrete'}}:{wall:{color:r.id==='bath'?'#c4beb0':'#e7dfd2',material:r.id==='bath'?'tile':'paint'},ceiling:{color:'#f3eee4',material:'paint'},floor:{color:['kitchen','bath','balcony','storage','equipment1','equipment2'].includes(r.id)?'#c8c1b2':'#b08c67',material:['kitchen','bath','balcony','storage','equipment1','equipment2'].includes(r.id)?'tile':'parquet'}}]));}
 function update(next=mode){mode=next;group.visible=preset==='a'&&$('showFurniture').checked;for(const g of Object.values(layers))g.visible=g.userData.layer!=='wall'||mode==='walk';$('showFurniture').disabled=preset==='bare';if(preset==='bare')$('showFurniture').checked=false;$('decorPreset').value=preset;$('decorStatus').textContent=preset==='a'?apartment.label+' · 家装 A：暖木、米白、深蓝，家具按本户型独立布置。'+(apartment.id==='c'?'次卧采用西北角窄衣柜，柜宽0.76m；床南侧约0.55m，适合单人通行。':''):'毛坯 · 无家具，水泥基底。';renderer.shadowMap.needsUpdate=true;}
 function apply(value,restoring=false){value=value==='a'?'a':'bare';if(value!==preset&&!restoring){if(value==='a'){bareFinishes=finishes.diagnostics.rooms;finishes.restore(aFinishes||presetPalette(value));$('showFurniture').checked=true;}else{aFinishes=finishes.diagnostics.rooms;finishes.restore(bareFinishes||presetPalette(value));}}preset=value;if(value==='a')build();update();}
 finishes.restore(presetPalette('bare'));$('decorPreset').addEventListener('change',e=>apply(e.target.value));
 return {apply,update,read:()=>({preset,bareFinishes,aFinishes}),restore(data){apply(data?.preset||'bare');},clearAt(x,z){if(preset!=='a'||!$('showFurniture').checked)return true;const px=x+3.1,pz=z+6.25,r=.13;return !items.some(b=>b.blocking&&px>b.min[0]-r&&px<b.max[0]+r&&pz>b.min[2]-r&&pz<b.max[2]+r)},itemsForDoor:()=>items,get diagnostics(){return {preset,built,visible:group.visible,parts,items,mounting,furnitureCount:preset==='a'?items.length:0,architectureUnchanged:true,family:apartment.id};}};
}

function createApartmentBuildingGhost(options){
 const data=window.HOUSE_APARTMENT,group=new THREE.Group();options.scene.add(group);let floor=18,height=3,total=24;
 const material=new THREE.LineBasicMaterial({color:'#487b83',transparent:true,opacity:.28,depthWrite:false});
 function rebuild(f,h,t){floor=f;height=h;total=t;group.traverse(m=>{if(m.geometry)m.geometry.dispose();});group.clear();const p=[];for(let level=0;level<=total;level++)for(let i=0;i<data.slab.length;i++){const a=data.slab[i],b=data.slab[(i+1)%data.slab.length],y=(level-floor+1)*height;p.push(a[0]-3.1,y,a[1]-6.25,b[0]-3.1,y,b[1]-6.25);}for(const a of data.slab)p.push(a[0]-3.1,-(floor-1)*height,a[1]-6.25,a[0]-3.1,(total-floor+1)*height,a[1]-6.25);const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(p,3));group.add(new THREE.LineSegments(g,material));}
 return {rebuild,update(mode){group.visible=mode==='orbit'&&document.getElementById('showBuilding').checked},get bounds(){return new THREE.Box3(new THREE.Vector3(-data.width/2,-(floor-1)*height,-data.depth/2),new THREE.Vector3(data.width/2,(total-floor+1)*height,data.depth/2))},get diagnostics(){return {visible:group.visible,floor,storeyHeight:height,totalFloors:total,bottom:-(floor-1)*height,top:(total-floor+1)*height,reference:'本户型叠层示意，楼内位置未经门牌核对'}}};
}

// Opt-in verification runs inside the browser being tested. No telemetry upload.
function createHouseMobileCheck({viewer,gl,mobile,isWeChat,showCase,clearMovement}){
 const report={schema:2,version:viewer.diagnostics.version,startedAt:new Date().toISOString(),userAgent:navigator.userAgent,browser:isWeChat?'WeChat':/Safari/.test(navigator.userAgent)&&!/Chrome|Chromium|Android/.test(navigator.userAgent)?'Safari/WebKit':'Browser',mobile,scope:'Results from this browser; physical-device identity and visual verdicts require human confirmation',precision:{},cases:[],errors:[]};
 for(const [name,type] of [['high',gl.HIGH_FLOAT],['medium',gl.MEDIUM_FLOAT]]){const p=gl.getShaderPrecisionFormat(gl.FRAGMENT_SHADER,type);report.precision[name]=p?{precision:p.precision,rangeMin:p.rangeMin,rangeMax:p.rangeMax}:null;}
 const plans=[{id:'bare-noon',preset:'bare',time:'noon',name:'毛坯 · 正午'},{id:'bare-night',preset:'bare',time:'night',name:'毛坯 · 夜晚'},{id:'a-noon',preset:'a',time:'noon',name:'家装 A · 正午'},{id:'a-night',preset:'a',time:'night',name:'家装 A · 夜晚'}];
 const panel=document.createElement('details');panel.id='mobileCheck';panel.open=true;panel.innerHTML=`<summary>V${report.version} · 本机显示检测</summary><p>逐项查看墙面、天花板和地板，再记录有无条纹。可收起面板并拖动视角。临时调整不保存，报告仅留在本页。</p><div class="check-step" role="status" aria-live="polite"></div><div class="check-buttons"><button data-action="previous">上一项</button><button data-action="next">下一项</button></div><div class="check-buttons"><button data-action="clear">此项无条纹</button><button data-action="striped">此项仍有条纹</button></div><p class="check-status" role="status" aria-live="polite"></p><div class="check-buttons"><button data-action="copy">复制检测报告</button><button data-action="download">下载报告</button></div><textarea aria-label="本机检测报告" readonly hidden></textarea><a href="?release=14.2">退出检测，返回看房</a>`;
 const style=document.createElement('style');style.textContent='#mobileCheck{position:fixed;z-index:30;right:12px;bottom:calc(12px + env(safe-area-inset-bottom,0px));width:min(350px,calc(100vw - 24px));max-height:44dvh;max-height:44vh;overflow:auto;padding:12px;border:1px solid #c9d9d0;border-radius:10px;background:#fffffff5;color:#263e34;box-shadow:0 4px 25px #18382b20;font-size:12px;line-height:1.6;touch-action:pan-y}#mobileCheck summary{font-size:14px;font-weight:650;cursor:pointer}#mobileCheck p{margin:7px 0}#mobileCheck .check-buttons{display:flex;gap:7px;margin:7px 0}#mobileCheck button{flex:1;min-height:40px;padding:6px;background:#e9f1ed;border-radius:5px}#mobileCheck button:disabled{opacity:.45}#mobileCheck textarea{width:100%;height:110px;font-size:11px;user-select:text}#mobileCheck a{color:#287b66}';document.head.appendChild(style);document.body.appendChild(panel);
 const step=panel.querySelector('.check-step'),status=panel.querySelector('.check-status'),textarea=panel.querySelector('textarea'),buttons=[...panel.querySelectorAll('button')];
 let index=0,busy=false;
 const releaseProbe=createHouseReleaseProbe({viewer,gl,panel,clearMovement});
 const fail=e=>{report.errors.push(String(e.message||e.reason?.message||'Runtime error').slice(0,500));};window.addEventListener('error',fail);window.addEventListener('unhandledrejection',fail);panel.addEventListener('pointerdown',clearMovement);
 function update(){const c=report.cases.find(c=>c.id===plans[index].id);step.textContent=`${index+1}/4 ${plans[index].name} · ${c?.visual==='clear'?'已记录无条纹':c?.visual==='striped'?'已记录仍有条纹':'等待目视确认'}`;panel.querySelector('[data-action=previous]').disabled=busy||index===0;panel.querySelector('[data-action=next]').disabled=busy||index===plans.length-1;}
 async function preview(){busy=true;buttons.forEach(b=>b.disabled=true);clearMovement();step.textContent='正在准备本项画面…';try{showCase(plans[index]);const before=viewer.frames,deadline=performance.now()+90000;const ready=()=>viewer.bakedMaps[0]===viewer.bakedMaps[1]&&viewer.staticLighting.ready&&viewer.staticLighting.enabled&&viewer.staticLighting.layout===plans[index].preset&&viewer.staticLighting.time===plans[index].time&&!viewer.staticLighting.error&&(viewer.renderQuality.effective==='light'||viewer.renderQuality.probeReady);while(performance.now()<deadline&&(viewer.frames<before+2||!ready()))await new Promise(r=>setTimeout(r,100));const old=report.cases.find(c=>c.id===plans[index].id),quality=viewer.renderQuality;const image=viewer.captureImage();const c={...plans[index],visual:old?.visual||'unconfirmed',capturedAt:new Date().toISOString(),framesAdvanced:viewer.frames-before,bakedMaps:viewer.bakedMaps,quality,staticLighting:viewer.staticLighting,diagnostics:viewer.diagnostics,canvasExported:image.startsWith('data:image/png')&&image.length>10000};c.automatic=c.framesAdvanced>0&&ready()&&!c.diagnostics.contextLost&&c.canvasExported&&!quality.reflectionError?'passed':'failed';if(old)report.cases[report.cases.indexOf(old)]=c;else report.cases.push(c);status.textContent=`渲染检查${c.automatic==='passed'?'通过':'未通过'}；${quality.ao?'屏幕接触阴影':'兼容烘焙阴影'}。请检查画面后记录。`;}catch(e){fail(e);status.textContent='本项检查失败：'+e.message;}finally{busy=false;buttons.forEach(b=>b.disabled=false);update();}}
 function json(){report.updatedAt=new Date().toISOString();report.releaseProbe=releaseProbe.snapshot();report.result=report.errors.length||report.cases.some(c=>c.automatic==='failed'||c.visual==='striped')?'issue-reported':report.cases.length===4&&report.cases.every(c=>c.visual==='clear')?'visual-check-passed':'awaiting-visual-check';return JSON.stringify(report,null,2);}
 panel.addEventListener('click',async e=>{const action=e.target.dataset.action;if(!action||busy)return;if(action==='next'||action==='previous'){index+=action==='next'?1:-1;await preview();}else if(action==='clear'||action==='striped'){const c=report.cases.find(c=>c.id===plans[index].id);if(c)c.visual=action==='clear'?'clear':'striped';update();status.textContent='已记录。完成四项后复制报告，在微信和系统浏览器分别检测。';}else if(action==='copy'){textarea.value=json();textarea.hidden=false;textarea.focus();textarea.select();try{await navigator.clipboard.writeText(textarea.value);status.textContent='报告已复制，可粘贴到对话中。';}catch{status.textContent='请长按报告文本并复制。';}}else if(action==='download'){const url=URL.createObjectURL(new Blob([json()],{type:'application/json'})),a=document.createElement('a');a.href=url;a.download='PHMT-mobile-check.json';a.click();setTimeout(()=>URL.revokeObjectURL(url),1000);}});
 preview();return {get report(){return JSON.parse(json());}};
}

// Opt-in, bounded in-page recording. No settings writes or telemetry requests.
function createHouseReleaseProbe({viewer,gl,panel,clearMovement}){
 const section=document.createElement('details');section.id='releaseProbe';
 section.innerHTML=`<summary>真机发布验收 · 10 分钟采样</summary><p>在实际手机上分别用系统浏览器和微信运行。开始后收起面板，正常漫游、旋转屏幕、切换时段与小区视图。后台停留会打断连续计时。采样不会自动判定真机验收通过。</p>
 <label>设备与系统<input name="device" placeholder="例如 iPhone 15 / iOS 版本"></label><label>运行环境<select name="identity"><option value="unconfirmed">尚未确认实体设备</option><option value="physical">实际手机（人工确认）</option><option value="simulation">电脑／模拟环境</option></select></label><label>本次启动<select name="launch"><option value="unknown">尚未区分</option><option value="cold">冷启动（已清除此站点缓存）</option><option value="warm">热启动（同版本再次打开）</option></select></label>
 <div class="check-buttons"><button data-probe="start">开始 10 分钟采样</button><button data-probe="stop" disabled>结束采样</button></div><p data-probe-status role="status" aria-live="polite">尚未采样</p>
 <label>发热／电量／操作与画面观察<textarea name="observations" placeholder="手工记录初始与结束温度感受、电量、卡顿、黑屏及控件情况"></textarea></label><label>系统进程内存（可选，附测量方式）<input name="processMemory" placeholder="网页无法直接读取；没有工具时填未测"></label>
 <div class="check-buttons"><button data-probe="restore">测试上下文恢复</button></div><p>恢复测试会短暂中断画面，应在连续采样结束后操作。温度、GPU 与进程内存不能由网页可靠读取；JS 堆只作为单独参考。报告随上方“复制／下载报告”一起导出。</p>`;
 panel.appendChild(section);
 const style=document.createElement('style');style.textContent='#mobileCheck:not([open]){width:auto;max-width:calc(100vw - 160px);left:50%;right:auto;transform:translateX(-50%);padding:8px 10px}#mobileCheck:not([open])>summary{min-height:28px}#mobileCheck button{min-height:44px}#releaseProbe{border-top:1px solid #b9cbc1;margin-top:10px;padding-top:8px}#releaseProbe label{display:block;margin:8px 0}#releaseProbe input,#releaseProbe select,#releaseProbe textarea{display:block;width:100%;min-height:44px;margin-top:3px;box-sizing:border-box;background:#fff;color:#263e34;border:1px solid #a6bcae;border-radius:4px;padding:6px;font-size:13px}#releaseProbe textarea{height:76px}';document.head.appendChild(style);
 const field=name=>section.querySelector('[name='+name+']'),status=section.querySelector('[data-probe-status]'),start=section.querySelector('[data-probe=start]'),stop=section.querySelector('[data-probe=stop]');
 const exit=panel.querySelector('a'),exitUrl=new URL(location.href);exitUrl.searchParams.delete('verify');exit.href=exitUrl.pathname+exitUrl.search;
 const navigation=performance.getEntriesByType('navigation')[0],resources=()=>{const entries=performance.getEntriesByType('resource');return {entries:entries.length,observedTransferBytes:entries.reduce((n,e)=>n+e.transferSize,0),encodedBodyBytes:entries.reduce((n,e)=>n+e.encodedBodySize,0),zeroTransferEntries:entries.filter(e=>!e.transferSize).length,note:'Resource Timing observations only; zero transfer does not prove zero network, especially with a service worker. Navigation reported separately.'};};
 let run=null,timer=null,raf=null,lastPoll=0,lastDraw=0,lastFrames=0,visibleStart=null,contextAt=null,restoreTest=null,observer=null;
 let longTasks=0,longTaskMs=0,readyMs=null;
 const events=[],orientation=[],interactions={},histogram=new Uint32Array(1001);
 const record=(type,data={})=>{if(events.length<200)events.push({type,atMs:Math.round(performance.now()),...data});};
 function orientationSample(){const v={width:innerWidth,height:innerHeight,orientation:innerWidth>innerHeight?'landscape':'portrait'};if(orientation.at(-1)?.orientation!==v.orientation){orientation.push({...v,atMs:Math.round(performance.now())});record('orientation',v);}}
 window.addEventListener('resize',orientationSample);orientationSample();
 document.addEventListener('click',e=>{const b=e.target.closest('button');if(b&&!panel.contains(b)){const id=b.id||b.dataset.time||b.dataset.mode||(b.dataset.room?'room:'+b.dataset.room:null)||(b.dataset.door?'door:'+b.dataset.door:null);if(id)interactions[id]=(interactions[id]||0)+1;}});
 document.addEventListener('change',e=>{if(!panel.contains(e.target)&&e.target.id)interactions[e.target.id]=(interactions[e.target.id]||0)+1;});
 function paint(){const active=run&&!run.endedAt;if(!active)return;const now=performance.now(),longest=Math.max(run.longestVisibleMs,visibleStart===null?0:now-visibleStart);status.textContent=`已采样 ${Math.floor((now-run.startMs)/1000)} 秒；最长连续前台 ${Math.floor(longest/1000)} / 600 秒。请持续移动查看房间与小区。`;}
 function finish(reason='manual'){
  if(!run||run.endedAt)return;
  const now=performance.now();if(visibleStart!==null)run.longestVisibleMs=Math.max(run.longestVisibleMs,now-visibleStart);
  run.endedAt=new Date().toISOString();run.endMs=now;run.endReason=reason;run.resourcesEnd=resources();
  clearInterval(timer);cancelAnimationFrame(raf);observer?.disconnect();start.disabled=false;stop.disabled=true;
  status.textContent=`采样已结束；最长连续前台 ${Math.floor(run.longestVisibleMs/1000)} 秒。${run.longestVisibleMs>=600000?'时长已达到 10 分钟，仍需核对设备与操作记录。':'尚未达到连续 10 分钟。'}`;
 }
 function poll(now){
  if(!run||run.endedAt)return;
  const frames=viewer.frames;
  if(!document.hidden&&frames!==lastFrames){if(lastDraw){const dt=now-lastDraw;histogram[Math.min(1000,Math.round(dt))]++;}lastDraw=now;}
  lastFrames=frames;
  if(now-lastPoll>=1000&&!document.hidden){const dt=now-lastPoll,delta=frames-run.previousFrames,camera=viewer.camera,angles=viewer.lookAngles,moved=camera.some((v,i)=>Math.abs(v-run.previousCamera[i])>.01)||angles.some((v,i)=>Math.abs(v-run.previousAngles[i])>.01);
   const sample={atMs:Math.round(now-run.startMs),intervalMs:Math.round(dt),fps:delta*1000/dt,moving:moved,mode:viewer.mode,time:viewer.daylight,quality:viewer.renderQuality.effective,lightingReady:viewer.staticLighting.ready,contextLost:viewer.diagnostics.contextLost,jsHeapBytes:performance.memory?.usedJSHeapSize??null};
   if(run.samples.length<1800)run.samples.push(sample);run.previousFrames=frames;run.previousCamera=camera;run.previousAngles=angles;lastPoll=now;
  }
  raf=requestAnimationFrame(poll);
 }
 document.addEventListener('visibilitychange',()=>{record(document.hidden?'hidden':'visible');if(!run||run.endedAt)return;const now=performance.now();if(document.hidden){if(visibleStart!==null)run.longestVisibleMs=Math.max(run.longestVisibleMs,now-visibleStart);visibleStart=null;run.backgroundInterruptions++;}else{visibleStart=now;run.previousFrames=viewer.frames;lastPoll=now;}lastDraw=0;});
 const canvas=gl.canvas;
 canvas.addEventListener('webglcontextlost',()=>{contextAt=performance.now();record('context-lost',{intentional:restoreTest?.result==='requested'});});
 canvas.addEventListener('webglcontextrestored',()=>{const lostMs=contextAt===null?null:performance.now()-contextAt;record('context-restored',{lostMs,intentional:restoreTest?.result==='requested'});const frames=viewer.frames,deadline=performance.now()+30000;const check=()=>{if(viewer.frames>=frames+2&&!viewer.diagnostics.contextLost){record('context-render-resumed',{intentional:restoreTest?.result==='requested'});if(restoreTest){restoreTest.result='resumed';restoreTest.completedAt=new Date().toISOString();}return;}if(performance.now()<deadline)setTimeout(check,250);else {record('context-render-timeout');if(restoreTest)restoreTest.result='timeout';}};setTimeout(check,250);});
 const stableTimer=setInterval(()=>{if(window.houseBoot?.ready&&viewer.staticLighting.ready&&(viewer.renderQuality.effective==='light'||viewer.renderQuality.probeReady)&&viewer.autoExposure.settled){readyMs=Math.round(performance.now());clearInterval(stableTimer);}},250);
 section.addEventListener('click',e=>{const action=e.target.dataset.probe;if(!action)return;clearMovement();
  if(action==='start'){
   if(run&&!run.endedAt)return;const now=performance.now();histogram.fill(0);longTasks=0;longTaskMs=0;
   run={startedAt:new Date().toISOString(),startMs:now,identityAtStart:field('identity').value,deviceAtStart:field('device').value,qualityAtStart:viewer.renderQuality,resourcesStart:resources(),samples:[],longestVisibleMs:0,backgroundInterruptions:0,previousFrames:viewer.frames,previousCamera:viewer.camera,previousAngles:viewer.lookAngles};visibleStart=document.hidden?null:now;lastDraw=0;lastPoll=now;lastFrames=viewer.frames;start.disabled=true;stop.disabled=false;
   if(window.PerformanceObserver&&PerformanceObserver.supportedEntryTypes?.includes('longtask')){observer=new PerformanceObserver(list=>{for(const entry of list.getEntries()){longTasks++;longTaskMs+=entry.duration;}});observer.observe({type:'longtask'});}
   timer=setInterval(()=>{paint();if(performance.now()-run.startMs>=1800000)finish('30-minute limit');},1000);raf=requestAnimationFrame(poll);paint();
  }else if(action==='stop')finish();else if(action==='restore'){
   if(run&&!run.endedAt){status.textContent='请先结束连续采样，再测试恢复。';return;}
   const extension=gl.getExtension('WEBGL_lose_context');restoreTest={requestedAt:new Date().toISOString(),result:extension?'requested':'unsupported'};
   if(extension){status.textContent='正在测试图形恢复…';extension.loseContext();setTimeout(()=>extension.restoreContext(),1200);setTimeout(()=>{if(restoreTest.result==='requested')restoreTest.result='timeout';status.textContent='上下文恢复：'+restoreTest.result;},32000);}else status.textContent='此浏览器不提供主动上下文恢复测试；已记录不支持。';
  }
 });
 return {snapshot(){const now=performance.now(),samples=run?.samples||[],sorted=samples.map(s=>s.fps).sort((a,b)=>a-b),percentile=p=>sorted.length?sorted[Math.floor((sorted.length-1)*p)]:null;
  return {schema:1,url:location.origin+location.pathname,device:field('device').value,identity:field('identity').value,launch:field('launch').value,observations:field('observations').value,processMemory:field('processMemory').value||null,measurementLimits:{fps:'Viewer frame increments observed by requestAnimationFrame; not GPU timings. Mobile rendering is capped near 30 fps.',memory:'JS heap when available; not process or GPU memory.',temperature:'Manual observation only; browser has no reliable thermal sensor.',realDevice:'Human declaration, never inferred from UA or viewport.'},startup:{navigation:navigation?{type:navigation.type,transferSize:navigation.transferSize,encodedBodySize:navigation.encodedBodySize,domContentLoadedMs:navigation.domContentLoadedEventEnd,loadMs:navigation.loadEventEnd}:null,stableLightingReflectionExposureMs:readyMs,serviceWorkerControlled:!!navigator.serviceWorker?.controller,resourceTiming:resources()},orientation,interactions,events,restoreTest,run:run?{startedAt:run.startedAt,endedAt:run.endedAt||null,endReason:run.endReason||null,durationMs:Math.round((run.endMs||now)-run.startMs),longestVisibleMs:Math.round(Math.max(run.longestVisibleMs,!run.endedAt&&visibleStart!==null?now-visibleStart:0)),backgroundInterruptions:run.backgroundInterruptions,identityAtStart:run.identityAtStart,deviceAtStart:run.deviceAtStart,qualityAtStart:run.qualityAtStart,samples,fps:{median:percentile(.5),p10:percentile(.1),min:sorted[0]??null},frameIntervalHistogramMs:Array.from(histogram),longTasks:{supported:!!window.PerformanceObserver&&PerformanceObserver.supportedEntryTypes?.includes('longtask'),count:longTasks,durationMs:longTaskMs},resourcesStart:run.resourcesStart,resourcesEnd:run.resourcesEnd||resources(),movingSamples:samples.filter(s=>s.moving).length}:null,verdict:'awaiting-human-review'};
 }};
}

/*! pako 2.1.0 https://github.com/nodeca/pako @license (MIT AND Zlib) */
!function(e,t){"object"==typeof exports&&"undefined"!=typeof module?t(exports):"function"==typeof define&&define.amd?define(["exports"],t):t((e="undefined"!=typeof globalThis?globalThis:e||self).pako={})}(this,(function(e){"use strict";var t=(e,t,i,n)=>{let a=65535&e|0,r=e>>>16&65535|0,o=0;for(;0!==i;){o=i>2e3?2e3:i,i-=o;do{a=a+t[n++]|0,r=r+a|0}while(--o);a%=65521,r%=65521}return a|r<<16|0};const i=new Uint32Array((()=>{let e,t=[];for(var i=0;i<256;i++){e=i;for(var n=0;n<8;n++)e=1&e?3988292384^e>>>1:e>>>1;t[i]=e}return t})());var n=(e,t,n,a)=>{const r=i,o=a+n;e^=-1;for(let i=a;i<o;i++)e=e>>>8^r[255&(e^t[i])];return-1^e};const a=16209;var r=function(e,t){let i,n,r,o,s,l,d,f,c,h,u,w,b,m,k,_,g,p,v,x,y,E,R,A;const Z=e.state;i=e.next_in,R=e.input,n=i+(e.avail_in-5),r=e.next_out,A=e.output,o=r-(t-e.avail_out),s=r+(e.avail_out-257),l=Z.dmax,d=Z.wsize,f=Z.whave,c=Z.wnext,h=Z.window,u=Z.hold,w=Z.bits,b=Z.lencode,m=Z.distcode,k=(1<<Z.lenbits)-1,_=(1<<Z.distbits)-1;e:do{w<15&&(u+=R[i++]<<w,w+=8,u+=R[i++]<<w,w+=8),g=b[u&k];t:for(;;){if(p=g>>>24,u>>>=p,w-=p,p=g>>>16&255,0===p)A[r++]=65535&g;else{if(!(16&p)){if(0==(64&p)){g=b[(65535&g)+(u&(1<<p)-1)];continue t}if(32&p){Z.mode=16191;break e}e.msg="invalid literal/length code",Z.mode=a;break e}v=65535&g,p&=15,p&&(w<p&&(u+=R[i++]<<w,w+=8),v+=u&(1<<p)-1,u>>>=p,w-=p),w<15&&(u+=R[i++]<<w,w+=8,u+=R[i++]<<w,w+=8),g=m[u&_];i:for(;;){if(p=g>>>24,u>>>=p,w-=p,p=g>>>16&255,!(16&p)){if(0==(64&p)){g=m[(65535&g)+(u&(1<<p)-1)];continue i}e.msg="invalid distance code",Z.mode=a;break e}if(x=65535&g,p&=15,w<p&&(u+=R[i++]<<w,w+=8,w<p&&(u+=R[i++]<<w,w+=8)),x+=u&(1<<p)-1,x>l){e.msg="invalid distance too far back",Z.mode=a;break e}if(u>>>=p,w-=p,p=r-o,x>p){if(p=x-p,p>f&&Z.sane){e.msg="invalid distance too far back",Z.mode=a;break e}if(y=0,E=h,0===c){if(y+=d-p,p<v){v-=p;do{A[r++]=h[y++]}while(--p);y=r-x,E=A}}else if(c<p){if(y+=d+c-p,p-=c,p<v){v-=p;do{A[r++]=h[y++]}while(--p);if(y=0,c<v){p=c,v-=p;do{A[r++]=h[y++]}while(--p);y=r-x,E=A}}}else if(y+=c-p,p<v){v-=p;do{A[r++]=h[y++]}while(--p);y=r-x,E=A}for(;v>2;)A[r++]=E[y++],A[r++]=E[y++],A[r++]=E[y++],v-=3;v&&(A[r++]=E[y++],v>1&&(A[r++]=E[y++]))}else{y=r-x;do{A[r++]=A[y++],A[r++]=A[y++],A[r++]=A[y++],v-=3}while(v>2);v&&(A[r++]=A[y++],v>1&&(A[r++]=A[y++]))}break}}break}}while(i<n&&r<s);v=w>>3,i-=v,w-=v<<3,u&=(1<<w)-1,e.next_in=i,e.next_out=r,e.avail_in=i<n?n-i+5:5-(i-n),e.avail_out=r<s?s-r+257:257-(r-s),Z.hold=u,Z.bits=w};const o=15,s=new Uint16Array([3,4,5,6,7,8,9,10,11,13,15,17,19,23,27,31,35,43,51,59,67,83,99,115,131,163,195,227,258,0,0]),l=new Uint8Array([16,16,16,16,16,16,16,16,17,17,17,17,18,18,18,18,19,19,19,19,20,20,20,20,21,21,21,21,16,72,78]),d=new Uint16Array([1,2,3,4,5,7,9,13,17,25,33,49,65,97,129,193,257,385,513,769,1025,1537,2049,3073,4097,6145,8193,12289,16385,24577,0,0]),f=new Uint8Array([16,16,16,16,17,17,18,18,19,19,20,20,21,21,22,22,23,23,24,24,25,25,26,26,27,27,28,28,29,29,64,64]);var c=(e,t,i,n,a,r,c,h)=>{const u=h.bits;let w,b,m,k,_,g,p=0,v=0,x=0,y=0,E=0,R=0,A=0,Z=0,S=0,T=0,O=null;const U=new Uint16Array(16),D=new Uint16Array(16);let I,B,N,C=null;for(p=0;p<=o;p++)U[p]=0;for(v=0;v<n;v++)U[t[i+v]]++;for(E=u,y=o;y>=1&&0===U[y];y--);if(E>y&&(E=y),0===y)return a[r++]=20971520,a[r++]=20971520,h.bits=1,0;for(x=1;x<y&&0===U[x];x++);for(E<x&&(E=x),Z=1,p=1;p<=o;p++)if(Z<<=1,Z-=U[p],Z<0)return-1;if(Z>0&&(0===e||1!==y))return-1;for(D[1]=0,p=1;p<o;p++)D[p+1]=D[p]+U[p];for(v=0;v<n;v++)0!==t[i+v]&&(c[D[t[i+v]]++]=v);if(0===e?(O=C=c,g=20):1===e?(O=s,C=l,g=257):(O=d,C=f,g=0),T=0,v=0,p=x,_=r,R=E,A=0,m=-1,S=1<<E,k=S-1,1===e&&S>852||2===e&&S>592)return 1;for(;;){I=p-A,c[v]+1<g?(B=0,N=c[v]):c[v]>=g?(B=C[c[v]-g],N=O[c[v]-g]):(B=96,N=0),w=1<<p-A,b=1<<R,x=b;do{b-=w,a[_+(T>>A)+b]=I<<24|B<<16|N|0}while(0!==b);for(w=1<<p-1;T&w;)w>>=1;if(0!==w?(T&=w-1,T+=w):T=0,v++,0==--U[p]){if(p===y)break;p=t[i+c[v]]}if(p>E&&(T&k)!==m){for(0===A&&(A=E),_+=x,R=p-A,Z=1<<R;R+A<y&&(Z-=U[R+A],!(Z<=0));)R++,Z<<=1;if(S+=1<<R,1===e&&S>852||2===e&&S>592)return 1;m=T&k,a[m]=E<<24|R<<16|_-r|0}}return 0!==T&&(a[_+T]=p-A<<24|64<<16|0),h.bits=E,0},h={Z_NO_FLUSH:0,Z_PARTIAL_FLUSH:1,Z_SYNC_FLUSH:2,Z_FULL_FLUSH:3,Z_FINISH:4,Z_BLOCK:5,Z_TREES:6,Z_OK:0,Z_STREAM_END:1,Z_NEED_DICT:2,Z_ERRNO:-1,Z_STREAM_ERROR:-2,Z_DATA_ERROR:-3,Z_MEM_ERROR:-4,Z_BUF_ERROR:-5,Z_NO_COMPRESSION:0,Z_BEST_SPEED:1,Z_BEST_COMPRESSION:9,Z_DEFAULT_COMPRESSION:-1,Z_FILTERED:1,Z_HUFFMAN_ONLY:2,Z_RLE:3,Z_FIXED:4,Z_DEFAULT_STRATEGY:0,Z_BINARY:0,Z_TEXT:1,Z_UNKNOWN:2,Z_DEFLATED:8};const{Z_FINISH:u,Z_BLOCK:w,Z_TREES:b,Z_OK:m,Z_STREAM_END:k,Z_NEED_DICT:_,Z_STREAM_ERROR:g,Z_DATA_ERROR:p,Z_MEM_ERROR:v,Z_BUF_ERROR:x,Z_DEFLATED:y}=h,E=16180,R=16190,A=16191,Z=16192,S=16194,T=16199,O=16200,U=16206,D=16209,I=e=>(e>>>24&255)+(e>>>8&65280)+((65280&e)<<8)+((255&e)<<24);function B(){this.strm=null,this.mode=0,this.last=!1,this.wrap=0,this.havedict=!1,this.flags=0,this.dmax=0,this.check=0,this.total=0,this.head=null,this.wbits=0,this.wsize=0,this.whave=0,this.wnext=0,this.window=null,this.hold=0,this.bits=0,this.length=0,this.offset=0,this.extra=0,this.lencode=null,this.distcode=null,this.lenbits=0,this.distbits=0,this.ncode=0,this.nlen=0,this.ndist=0,this.have=0,this.next=null,this.lens=new Uint16Array(320),this.work=new Uint16Array(288),this.lendyn=null,this.distdyn=null,this.sane=0,this.back=0,this.was=0}const N=e=>{if(!e)return 1;const t=e.state;return!t||t.strm!==e||t.mode<E||t.mode>16211?1:0},C=e=>{if(N(e))return g;const t=e.state;return e.total_in=e.total_out=t.total=0,e.msg="",t.wrap&&(e.adler=1&t.wrap),t.mode=E,t.last=0,t.havedict=0,t.flags=-1,t.dmax=32768,t.head=null,t.hold=0,t.bits=0,t.lencode=t.lendyn=new Int32Array(852),t.distcode=t.distdyn=new Int32Array(592),t.sane=1,t.back=-1,m},z=e=>{if(N(e))return g;const t=e.state;return t.wsize=0,t.whave=0,t.wnext=0,C(e)},F=(e,t)=>{let i;if(N(e))return g;const n=e.state;return t<0?(i=0,t=-t):(i=5+(t>>4),t<48&&(t&=15)),t&&(t<8||t>15)?g:(null!==n.window&&n.wbits!==t&&(n.window=null),n.wrap=i,n.wbits=t,z(e))},L=(e,t)=>{if(!e)return g;const i=new B;e.state=i,i.strm=e,i.window=null,i.mode=E;const n=F(e,t);return n!==m&&(e.state=null),n};let M,H,j=!0;const K=e=>{if(j){M=new Int32Array(512),H=new Int32Array(32);let t=0;for(;t<144;)e.lens[t++]=8;for(;t<256;)e.lens[t++]=9;for(;t<280;)e.lens[t++]=7;for(;t<288;)e.lens[t++]=8;for(c(1,e.lens,0,288,M,0,e.work,{bits:9}),t=0;t<32;)e.lens[t++]=5;c(2,e.lens,0,32,H,0,e.work,{bits:5}),j=!1}e.lencode=M,e.lenbits=9,e.distcode=H,e.distbits=5},P=(e,t,i,n)=>{let a;const r=e.state;return null===r.window&&(r.wsize=1<<r.wbits,r.wnext=0,r.whave=0,r.window=new Uint8Array(r.wsize)),n>=r.wsize?(r.window.set(t.subarray(i-r.wsize,i),0),r.wnext=0,r.whave=r.wsize):(a=r.wsize-r.wnext,a>n&&(a=n),r.window.set(t.subarray(i-n,i-n+a),r.wnext),(n-=a)?(r.window.set(t.subarray(i-n,i),0),r.wnext=n,r.whave=r.wsize):(r.wnext+=a,r.wnext===r.wsize&&(r.wnext=0),r.whave<r.wsize&&(r.whave+=a))),0};var Y={inflateReset:z,inflateReset2:F,inflateResetKeep:C,inflateInit:e=>L(e,15),inflateInit2:L,inflate:(e,i)=>{let a,o,s,l,d,f,h,B,C,z,F,L,M,H,j,Y,G,X,W,q,J,Q,V=0;const $=new Uint8Array(4);let ee,te;const ie=new Uint8Array([16,17,18,0,8,7,9,6,10,5,11,4,12,3,13,2,14,1,15]);if(N(e)||!e.output||!e.input&&0!==e.avail_in)return g;a=e.state,a.mode===A&&(a.mode=Z),d=e.next_out,s=e.output,h=e.avail_out,l=e.next_in,o=e.input,f=e.avail_in,B=a.hold,C=a.bits,z=f,F=h,Q=m;e:for(;;)switch(a.mode){case E:if(0===a.wrap){a.mode=Z;break}for(;C<16;){if(0===f)break e;f--,B+=o[l++]<<C,C+=8}if(2&a.wrap&&35615===B){0===a.wbits&&(a.wbits=15),a.check=0,$[0]=255&B,$[1]=B>>>8&255,a.check=n(a.check,$,2,0),B=0,C=0,a.mode=16181;break}if(a.head&&(a.head.done=!1),!(1&a.wrap)||(((255&B)<<8)+(B>>8))%31){e.msg="incorrect header check",a.mode=D;break}if((15&B)!==y){e.msg="unknown compression method",a.mode=D;break}if(B>>>=4,C-=4,J=8+(15&B),0===a.wbits&&(a.wbits=J),J>15||J>a.wbits){e.msg="invalid window size",a.mode=D;break}a.dmax=1<<a.wbits,a.flags=0,e.adler=a.check=1,a.mode=512&B?16189:A,B=0,C=0;break;case 16181:for(;C<16;){if(0===f)break e;f--,B+=o[l++]<<C,C+=8}if(a.flags=B,(255&a.flags)!==y){e.msg="unknown compression method",a.mode=D;break}if(57344&a.flags){e.msg="unknown header flags set",a.mode=D;break}a.head&&(a.head.text=B>>8&1),512&a.flags&&4&a.wrap&&($[0]=255&B,$[1]=B>>>8&255,a.check=n(a.check,$,2,0)),B=0,C=0,a.mode=16182;case 16182:for(;C<32;){if(0===f)break e;f--,B+=o[l++]<<C,C+=8}a.head&&(a.head.time=B),512&a.flags&&4&a.wrap&&($[0]=255&B,$[1]=B>>>8&255,$[2]=B>>>16&255,$[3]=B>>>24&255,a.check=n(a.check,$,4,0)),B=0,C=0,a.mode=16183;case 16183:for(;C<16;){if(0===f)break e;f--,B+=o[l++]<<C,C+=8}a.head&&(a.head.xflags=255&B,a.head.os=B>>8),512&a.flags&&4&a.wrap&&($[0]=255&B,$[1]=B>>>8&255,a.check=n(a.check,$,2,0)),B=0,C=0,a.mode=16184;case 16184:if(1024&a.flags){for(;C<16;){if(0===f)break e;f--,B+=o[l++]<<C,C+=8}a.length=B,a.head&&(a.head.extra_len=B),512&a.flags&&4&a.wrap&&($[0]=255&B,$[1]=B>>>8&255,a.check=n(a.check,$,2,0)),B=0,C=0}else a.head&&(a.head.extra=null);a.mode=16185;case 16185:if(1024&a.flags&&(L=a.length,L>f&&(L=f),L&&(a.head&&(J=a.head.extra_len-a.length,a.head.extra||(a.head.extra=new Uint8Array(a.head.extra_len)),a.head.extra.set(o.subarray(l,l+L),J)),512&a.flags&&4&a.wrap&&(a.check=n(a.check,o,L,l)),f-=L,l+=L,a.length-=L),a.length))break e;a.length=0,a.mode=16186;case 16186:if(2048&a.flags){if(0===f)break e;L=0;do{J=o[l+L++],a.head&&J&&a.length<65536&&(a.head.name+=String.fromCharCode(J))}while(J&&L<f);if(512&a.flags&&4&a.wrap&&(a.check=n(a.check,o,L,l)),f-=L,l+=L,J)break e}else a.head&&(a.head.name=null);a.length=0,a.mode=16187;case 16187:if(4096&a.flags){if(0===f)break e;L=0;do{J=o[l+L++],a.head&&J&&a.length<65536&&(a.head.comment+=String.fromCharCode(J))}while(J&&L<f);if(512&a.flags&&4&a.wrap&&(a.check=n(a.check,o,L,l)),f-=L,l+=L,J)break e}else a.head&&(a.head.comment=null);a.mode=16188;case 16188:if(512&a.flags){for(;C<16;){if(0===f)break e;f--,B+=o[l++]<<C,C+=8}if(4&a.wrap&&B!==(65535&a.check)){e.msg="header crc mismatch",a.mode=D;break}B=0,C=0}a.head&&(a.head.hcrc=a.flags>>9&1,a.head.done=!0),e.adler=a.check=0,a.mode=A;break;case 16189:for(;C<32;){if(0===f)break e;f--,B+=o[l++]<<C,C+=8}e.adler=a.check=I(B),B=0,C=0,a.mode=R;case R:if(0===a.havedict)return e.next_out=d,e.avail_out=h,e.next_in=l,e.avail_in=f,a.hold=B,a.bits=C,_;e.adler=a.check=1,a.mode=A;case A:if(i===w||i===b)break e;case Z:if(a.last){B>>>=7&C,C-=7&C,a.mode=U;break}for(;C<3;){if(0===f)break e;f--,B+=o[l++]<<C,C+=8}switch(a.last=1&B,B>>>=1,C-=1,3&B){case 0:a.mode=16193;break;case 1:if(K(a),a.mode=T,i===b){B>>>=2,C-=2;break e}break;case 2:a.mode=16196;break;case 3:e.msg="invalid block type",a.mode=D}B>>>=2,C-=2;break;case 16193:for(B>>>=7&C,C-=7&C;C<32;){if(0===f)break e;f--,B+=o[l++]<<C,C+=8}if((65535&B)!=(B>>>16^65535)){e.msg="invalid stored block lengths",a.mode=D;break}if(a.length=65535&B,B=0,C=0,a.mode=S,i===b)break e;case S:a.mode=16195;case 16195:if(L=a.length,L){if(L>f&&(L=f),L>h&&(L=h),0===L)break e;s.set(o.subarray(l,l+L),d),f-=L,l+=L,h-=L,d+=L,a.length-=L;break}a.mode=A;break;case 16196:for(;C<14;){if(0===f)break e;f--,B+=o[l++]<<C,C+=8}if(a.nlen=257+(31&B),B>>>=5,C-=5,a.ndist=1+(31&B),B>>>=5,C-=5,a.ncode=4+(15&B),B>>>=4,C-=4,a.nlen>286||a.ndist>30){e.msg="too many length or distance symbols",a.mode=D;break}a.have=0,a.mode=16197;case 16197:for(;a.have<a.ncode;){for(;C<3;){if(0===f)break e;f--,B+=o[l++]<<C,C+=8}a.lens[ie[a.have++]]=7&B,B>>>=3,C-=3}for(;a.have<19;)a.lens[ie[a.have++]]=0;if(a.lencode=a.lendyn,a.lenbits=7,ee={bits:a.lenbits},Q=c(0,a.lens,0,19,a.lencode,0,a.work,ee),a.lenbits=ee.bits,Q){e.msg="invalid code lengths set",a.mode=D;break}a.have=0,a.mode=16198;case 16198:for(;a.have<a.nlen+a.ndist;){for(;V=a.lencode[B&(1<<a.lenbits)-1],j=V>>>24,Y=V>>>16&255,G=65535&V,!(j<=C);){if(0===f)break e;f--,B+=o[l++]<<C,C+=8}if(G<16)B>>>=j,C-=j,a.lens[a.have++]=G;else{if(16===G){for(te=j+2;C<te;){if(0===f)break e;f--,B+=o[l++]<<C,C+=8}if(B>>>=j,C-=j,0===a.have){e.msg="invalid bit length repeat",a.mode=D;break}J=a.lens[a.have-1],L=3+(3&B),B>>>=2,C-=2}else if(17===G){for(te=j+3;C<te;){if(0===f)break e;f--,B+=o[l++]<<C,C+=8}B>>>=j,C-=j,J=0,L=3+(7&B),B>>>=3,C-=3}else{for(te=j+7;C<te;){if(0===f)break e;f--,B+=o[l++]<<C,C+=8}B>>>=j,C-=j,J=0,L=11+(127&B),B>>>=7,C-=7}if(a.have+L>a.nlen+a.ndist){e.msg="invalid bit length repeat",a.mode=D;break}for(;L--;)a.lens[a.have++]=J}}if(a.mode===D)break;if(0===a.lens[256]){e.msg="invalid code -- missing end-of-block",a.mode=D;break}if(a.lenbits=9,ee={bits:a.lenbits},Q=c(1,a.lens,0,a.nlen,a.lencode,0,a.work,ee),a.lenbits=ee.bits,Q){e.msg="invalid literal/lengths set",a.mode=D;break}if(a.distbits=6,a.distcode=a.distdyn,ee={bits:a.distbits},Q=c(2,a.lens,a.nlen,a.ndist,a.distcode,0,a.work,ee),a.distbits=ee.bits,Q){e.msg="invalid distances set",a.mode=D;break}if(a.mode=T,i===b)break e;case T:a.mode=O;case O:if(f>=6&&h>=258){e.next_out=d,e.avail_out=h,e.next_in=l,e.avail_in=f,a.hold=B,a.bits=C,r(e,F),d=e.next_out,s=e.output,h=e.avail_out,l=e.next_in,o=e.input,f=e.avail_in,B=a.hold,C=a.bits,a.mode===A&&(a.back=-1);break}for(a.back=0;V=a.lencode[B&(1<<a.lenbits)-1],j=V>>>24,Y=V>>>16&255,G=65535&V,!(j<=C);){if(0===f)break e;f--,B+=o[l++]<<C,C+=8}if(Y&&0==(240&Y)){for(X=j,W=Y,q=G;V=a.lencode[q+((B&(1<<X+W)-1)>>X)],j=V>>>24,Y=V>>>16&255,G=65535&V,!(X+j<=C);){if(0===f)break e;f--,B+=o[l++]<<C,C+=8}B>>>=X,C-=X,a.back+=X}if(B>>>=j,C-=j,a.back+=j,a.length=G,0===Y){a.mode=16205;break}if(32&Y){a.back=-1,a.mode=A;break}if(64&Y){e.msg="invalid literal/length code",a.mode=D;break}a.extra=15&Y,a.mode=16201;case 16201:if(a.extra){for(te=a.extra;C<te;){if(0===f)break e;f--,B+=o[l++]<<C,C+=8}a.length+=B&(1<<a.extra)-1,B>>>=a.extra,C-=a.extra,a.back+=a.extra}a.was=a.length,a.mode=16202;case 16202:for(;V=a.distcode[B&(1<<a.distbits)-1],j=V>>>24,Y=V>>>16&255,G=65535&V,!(j<=C);){if(0===f)break e;f--,B+=o[l++]<<C,C+=8}if(0==(240&Y)){for(X=j,W=Y,q=G;V=a.distcode[q+((B&(1<<X+W)-1)>>X)],j=V>>>24,Y=V>>>16&255,G=65535&V,!(X+j<=C);){if(0===f)break e;f--,B+=o[l++]<<C,C+=8}B>>>=X,C-=X,a.back+=X}if(B>>>=j,C-=j,a.back+=j,64&Y){e.msg="invalid distance code",a.mode=D;break}a.offset=G,a.extra=15&Y,a.mode=16203;case 16203:if(a.extra){for(te=a.extra;C<te;){if(0===f)break e;f--,B+=o[l++]<<C,C+=8}a.offset+=B&(1<<a.extra)-1,B>>>=a.extra,C-=a.extra,a.back+=a.extra}if(a.offset>a.dmax){e.msg="invalid distance too far back",a.mode=D;break}a.mode=16204;case 16204:if(0===h)break e;if(L=F-h,a.offset>L){if(L=a.offset-L,L>a.whave&&a.sane){e.msg="invalid distance too far back",a.mode=D;break}L>a.wnext?(L-=a.wnext,M=a.wsize-L):M=a.wnext-L,L>a.length&&(L=a.length),H=a.window}else H=s,M=d-a.offset,L=a.length;L>h&&(L=h),h-=L,a.length-=L;do{s[d++]=H[M++]}while(--L);0===a.length&&(a.mode=O);break;case 16205:if(0===h)break e;s[d++]=a.length,h--,a.mode=O;break;case U:if(a.wrap){for(;C<32;){if(0===f)break e;f--,B|=o[l++]<<C,C+=8}if(F-=h,e.total_out+=F,a.total+=F,4&a.wrap&&F&&(e.adler=a.check=a.flags?n(a.check,s,F,d-F):t(a.check,s,F,d-F)),F=h,4&a.wrap&&(a.flags?B:I(B))!==a.check){e.msg="incorrect data check",a.mode=D;break}B=0,C=0}a.mode=16207;case 16207:if(a.wrap&&a.flags){for(;C<32;){if(0===f)break e;f--,B+=o[l++]<<C,C+=8}if(4&a.wrap&&B!==(4294967295&a.total)){e.msg="incorrect length check",a.mode=D;break}B=0,C=0}a.mode=16208;case 16208:Q=k;break e;case D:Q=p;break e;case 16210:return v;default:return g}return e.next_out=d,e.avail_out=h,e.next_in=l,e.avail_in=f,a.hold=B,a.bits=C,(a.wsize||F!==e.avail_out&&a.mode<D&&(a.mode<U||i!==u))&&P(e,e.output,e.next_out,F-e.avail_out),z-=e.avail_in,F-=e.avail_out,e.total_in+=z,e.total_out+=F,a.total+=F,4&a.wrap&&F&&(e.adler=a.check=a.flags?n(a.check,s,F,e.next_out-F):t(a.check,s,F,e.next_out-F)),e.data_type=a.bits+(a.last?64:0)+(a.mode===A?128:0)+(a.mode===T||a.mode===S?256:0),(0===z&&0===F||i===u)&&Q===m&&(Q=x),Q},inflateEnd:e=>{if(N(e))return g;let t=e.state;return t.window&&(t.window=null),e.state=null,m},inflateGetHeader:(e,t)=>{if(N(e))return g;const i=e.state;return 0==(2&i.wrap)?g:(i.head=t,t.done=!1,m)},inflateSetDictionary:(e,i)=>{const n=i.length;let a,r,o;return N(e)?g:(a=e.state,0!==a.wrap&&a.mode!==R?g:a.mode===R&&(r=1,r=t(r,i,n,0),r!==a.check)?p:(o=P(e,i,n,n),o?(a.mode=16210,v):(a.havedict=1,m)))},inflateInfo:"pako inflate (from Nodeca project)"};const G=(e,t)=>Object.prototype.hasOwnProperty.call(e,t);var X=function(e){const t=Array.prototype.slice.call(arguments,1);for(;t.length;){const i=t.shift();if(i){if("object"!=typeof i)throw new TypeError(i+"must be non-object");for(const t in i)G(i,t)&&(e[t]=i[t])}}return e},W=e=>{let t=0;for(let i=0,n=e.length;i<n;i++)t+=e[i].length;const i=new Uint8Array(t);for(let t=0,n=0,a=e.length;t<a;t++){let a=e[t];i.set(a,n),n+=a.length}return i};let q=!0;try{String.fromCharCode.apply(null,new Uint8Array(1))}catch(e){q=!1}const J=new Uint8Array(256);for(let e=0;e<256;e++)J[e]=e>=252?6:e>=248?5:e>=240?4:e>=224?3:e>=192?2:1;J[254]=J[254]=1;var Q=e=>{if("function"==typeof TextEncoder&&TextEncoder.prototype.encode)return(new TextEncoder).encode(e);let t,i,n,a,r,o=e.length,s=0;for(a=0;a<o;a++)i=e.charCodeAt(a),55296==(64512&i)&&a+1<o&&(n=e.charCodeAt(a+1),56320==(64512&n)&&(i=65536+(i-55296<<10)+(n-56320),a++)),s+=i<128?1:i<2048?2:i<65536?3:4;for(t=new Uint8Array(s),r=0,a=0;r<s;a++)i=e.charCodeAt(a),55296==(64512&i)&&a+1<o&&(n=e.charCodeAt(a+1),56320==(64512&n)&&(i=65536+(i-55296<<10)+(n-56320),a++)),i<128?t[r++]=i:i<2048?(t[r++]=192|i>>>6,t[r++]=128|63&i):i<65536?(t[r++]=224|i>>>12,t[r++]=128|i>>>6&63,t[r++]=128|63&i):(t[r++]=240|i>>>18,t[r++]=128|i>>>12&63,t[r++]=128|i>>>6&63,t[r++]=128|63&i);return t},V=(e,t)=>{const i=t||e.length;if("function"==typeof TextDecoder&&TextDecoder.prototype.decode)return(new TextDecoder).decode(e.subarray(0,t));let n,a;const r=new Array(2*i);for(a=0,n=0;n<i;){let t=e[n++];if(t<128){r[a++]=t;continue}let o=J[t];if(o>4)r[a++]=65533,n+=o-1;else{for(t&=2===o?31:3===o?15:7;o>1&&n<i;)t=t<<6|63&e[n++],o--;o>1?r[a++]=65533:t<65536?r[a++]=t:(t-=65536,r[a++]=55296|t>>10&1023,r[a++]=56320|1023&t)}}return((e,t)=>{if(t<65534&&e.subarray&&q)return String.fromCharCode.apply(null,e.length===t?e:e.subarray(0,t));let i="";for(let n=0;n<t;n++)i+=String.fromCharCode(e[n]);return i})(r,a)},$=(e,t)=>{(t=t||e.length)>e.length&&(t=e.length);let i=t-1;for(;i>=0&&128==(192&e[i]);)i--;return i<0||0===i?t:i+J[e[i]]>t?i:t},ee={2:"need dictionary",1:"stream end",0:"","-1":"file error","-2":"stream error","-3":"data error","-4":"insufficient memory","-5":"buffer error","-6":"incompatible version"};var te=function(){this.input=null,this.next_in=0,this.avail_in=0,this.total_in=0,this.output=null,this.next_out=0,this.avail_out=0,this.total_out=0,this.msg="",this.state=null,this.data_type=2,this.adler=0};var ie=function(){this.text=0,this.time=0,this.xflags=0,this.os=0,this.extra=null,this.extra_len=0,this.name="",this.comment="",this.hcrc=0,this.done=!1};const ne=Object.prototype.toString,{Z_NO_FLUSH:ae,Z_FINISH:re,Z_OK:oe,Z_STREAM_END:se,Z_NEED_DICT:le,Z_STREAM_ERROR:de,Z_DATA_ERROR:fe,Z_MEM_ERROR:ce}=h;function he(e){this.options=X({chunkSize:65536,windowBits:15,to:""},e||{});const t=this.options;t.raw&&t.windowBits>=0&&t.windowBits<16&&(t.windowBits=-t.windowBits,0===t.windowBits&&(t.windowBits=-15)),!(t.windowBits>=0&&t.windowBits<16)||e&&e.windowBits||(t.windowBits+=32),t.windowBits>15&&t.windowBits<48&&0==(15&t.windowBits)&&(t.windowBits|=15),this.err=0,this.msg="",this.ended=!1,this.chunks=[],this.strm=new te,this.strm.avail_out=0;let i=Y.inflateInit2(this.strm,t.windowBits);if(i!==oe)throw new Error(ee[i]);if(this.header=new ie,Y.inflateGetHeader(this.strm,this.header),t.dictionary&&("string"==typeof t.dictionary?t.dictionary=Q(t.dictionary):"[object ArrayBuffer]"===ne.call(t.dictionary)&&(t.dictionary=new Uint8Array(t.dictionary)),t.raw&&(i=Y.inflateSetDictionary(this.strm,t.dictionary),i!==oe)))throw new Error(ee[i])}function ue(e,t){const i=new he(t);if(i.push(e),i.err)throw i.msg||ee[i.err];return i.result}he.prototype.push=function(e,t){const i=this.strm,n=this.options.chunkSize,a=this.options.dictionary;let r,o,s;if(this.ended)return!1;for(o=t===~~t?t:!0===t?re:ae,"[object ArrayBuffer]"===ne.call(e)?i.input=new Uint8Array(e):i.input=e,i.next_in=0,i.avail_in=i.input.length;;){for(0===i.avail_out&&(i.output=new Uint8Array(n),i.next_out=0,i.avail_out=n),r=Y.inflate(i,o),r===le&&a&&(r=Y.inflateSetDictionary(i,a),r===oe?r=Y.inflate(i,o):r===fe&&(r=le));i.avail_in>0&&r===se&&i.state.wrap>0&&0!==e[i.next_in];)Y.inflateReset(i),r=Y.inflate(i,o);switch(r){case de:case fe:case le:case ce:return this.onEnd(r),this.ended=!0,!1}if(s=i.avail_out,i.next_out&&(0===i.avail_out||r===se))if("string"===this.options.to){let e=$(i.output,i.next_out),t=i.next_out-e,a=V(i.output,e);i.next_out=t,i.avail_out=n-t,t&&i.output.set(i.output.subarray(e,e+t),0),this.onData(a)}else this.onData(i.output.length===i.next_out?i.output:i.output.subarray(0,i.next_out));if(r!==oe||0!==s){if(r===se)return r=Y.inflateEnd(this.strm),this.onEnd(r),this.ended=!0,!0;if(0===i.avail_in)break}}return!0},he.prototype.onData=function(e){this.chunks.push(e)},he.prototype.onEnd=function(e){e===oe&&("string"===this.options.to?this.result=this.chunks.join(""):this.result=W(this.chunks)),this.chunks=[],this.err=e,this.msg=this.strm.msg};var we=he,be=ue,me=function(e,t){return(t=t||{}).raw=!0,ue(e,t)},ke=ue,_e=h,ge={Inflate:we,inflate:be,inflateRaw:me,ungzip:ke,constants:_e};e.Inflate=we,e.constants=_e,e.default=ge,e.inflate=be,e.inflateRaw=me,e.ungzip=ke,Object.defineProperty(e,"__esModule",{value:!0})}));
